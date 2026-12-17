param(
  [Parameter(Mandatory=$true)][ValidatePattern('^COM[1-9][0-9]*$')][string]$Port,
  [Parameter(Mandatory=$true)][ValidatePattern('^F[0-9A-F]{12}$')][string]$Id,
  [string]$OutFile
)
$ErrorActionPreference = 'Stop'
$Id = $Id.ToUpperInvariant()
if (-not $OutFile) { $OutFile = "received-$Id.bin" }
$dst = $ExecutionContext.SessionState.Path.GetUnresolvedProviderPathFromPSPath($OutFile)
if ([IO.File]::Exists($dst)) { throw "Already exists: $dst" }
$tmp = "$dst.$([guid]::NewGuid().ToString('N')).part"

function Read-Pl3Line($Serial) {
  $buf = New-Object byte[] 1024
  for ($j = 0; $j -lt $buf.Length; $j++) {
    $b = $Serial.ReadByte()
    if ($b -eq 10) {
      return [Text.Encoding]::UTF8.GetString($buf, 0, $j).TrimEnd([char]13)
    }
    if ($b -lt 0) { throw 'Unexpected end of stream' }
    $buf[$j] = [byte]$b
  }
  throw 'PL3 header too long'
}

$poly = [uint32]3988292384
$table = New-Object uint32[] 256
for ($i = 0; $i -lt 256; $i++) {
  $c = [uint32]$i
  for ($j = 0; $j -lt 8; $j++) {
    if ($c -band 1) { $c = ($c -shr 1) -bxor $poly }
    else { $c = $c -shr 1 }
  }
  $table[$i] = $c
}

$s = [IO.Ports.SerialPort]::new($Port, 115200, [IO.Ports.Parity]::None, 8, [IO.Ports.StopBits]::One)
$s.DtrEnable = $true
$s.ReadTimeout = 10000
$s.WriteTimeout = 3000
$f = $null
try {
  $s.Open()
  $s.Write("PL3 FILES`n")
  $found = $false
  $end = $false
  for ($i = 0; $i -le 64; $i++) {
    $line = Read-Pl3Line $s
    if ($line -ceq 'END') { $end = $true; break }
    if ($line -cnotmatch '^ITEM (F[0-9A-F]{12}) ([0-9]{1,9}) ([0-9a-f]{8}) ([^ ]+) (.+)$') {
      throw "Unexpected PL3 response: $line"
    }
    if ($Matches[1] -ceq $Id) {
      $size = [int]$Matches[2]
      $expected = $Matches[3]
      $name = $Matches[5]
      $found = $true
    }
  }
  if (-not $end -or -not $found) { throw "Outbox ID not found or list incomplete: $Id" }
  if ($size -gt 200000000) { throw 'File too large' }
  Write-Host "$name ($size bytes) -> $dst"
  if ((Read-Host 'Type YES to receive') -cne 'YES') { return }

  $f = [IO.File]::Open($tmp, [IO.FileMode]::CreateNew, [IO.FileAccess]::Write)
  $s.Write("PL3 GET $Id $size $expected`n")
  $header = Read-Pl3Line $s
  if ($header -cne "BEGIN $size $expected") { throw "Unexpected PL3 response: $header" }
  $buf = New-Object byte[] 16384
  $crc = [uint32]::MaxValue
  $left = $size
  while ($left -gt 0) {
    $n = $s.Read($buf, 0, [Math]::Min($buf.Length, $left))
    if ($n -le 0) { throw 'File stream interrupted' }
    $f.Write($buf, 0, $n)
    for ($i = 0; $i -lt $n; $i++) {
      $idx = ($crc -bxor [uint32]$buf[$i]) -band 255
      $crc = ($crc -shr 8) -bxor $table[$idx]
    }
    $left -= $n
  }
  if ((Read-Pl3Line $s) -cne 'END') { throw 'Missing PL3 footer' }
  $actual = ($crc -bxor [uint32]::MaxValue).ToString('x8')
  if ($actual -cne $expected) { throw "CRC mismatch: $actual expected $expected" }
  $f.Dispose()
  $f = $null
  [IO.File]::Move($tmp, $dst)
  Write-Host "Saved: $dst"
} finally {
  if ($null -ne $f) { $f.Dispose() }
  $s.Dispose()
  if ([IO.File]::Exists($tmp)) { [IO.File]::Delete($tmp) }
}
