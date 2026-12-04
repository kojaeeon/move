param(
    [ValidatePattern('^OpenIDEA_\d+\.\d+\.\d+_windows_x64_portable\.zip$')]
    [string]$ZipName
)
$ErrorActionPreference = 'Stop'

if (-not $ZipName) {
    $checksums = @(Get-ChildItem -LiteralPath $PSScriptRoot -File |
        Where-Object Name -Match '^OpenIDEA_\d+\.\d+\.\d+_windows_x64_portable\.zip\.sha256$')
    if ($checksums.Count -ne 1) {
        throw 'Keep one OpenIDEA .zip.sha256 file in this folder or specify -ZipName.'
    }
    $ZipName = $checksums[0].Name -replace '\.sha256$', ''
}
$zipPath = Join-Path $PSScriptRoot $ZipName
$checksumPath = "$zipPath.sha256"
$line = (Get-Content -Raw -LiteralPath $checksumPath).Trim()
if ($line -notmatch ('^([0-9a-f]{64})\s+\*?' + [regex]::Escape($ZipName) + '$')) {
    throw 'Invalid SHA-256 file for this ZIP.'
}
$expected = $Matches[1]
if (Test-Path -LiteralPath $zipPath) {
    if ((Get-FileHash -LiteralPath $zipPath -Algorithm SHA256).Hash -ine $expected) {
        throw "Existing ZIP has a different checksum. Move it out of this folder first: $zipPath"
    }
    Write-Output "Already verified: $zipPath"
    return
}

$pattern = '^' + [regex]::Escape($ZipName) + '\.\d{3}$'
$parts = @(Get-ChildItem -LiteralPath $PSScriptRoot -File |
    Where-Object Name -Match $pattern | Sort-Object Name)
if ($parts.Count -lt 2) { throw 'At least two split ZIP files are required.' }
for ($i = 0; $i -lt $parts.Count; $i++) {
    if ($parts[$i].Name -cne ('{0}.{1:000}' -f $ZipName, ($i + 1))) {
        throw "Missing part $($i + 1). Download all parts again."
    }
}
$temp = Join-Path $PSScriptRoot ([guid]::NewGuid().ToString() + '.tmp')
try {
    $output = [IO.File]::Open($temp, [IO.FileMode]::CreateNew)
    try {
        foreach ($part in $parts) {
            $inputStream = $part.OpenRead()
            try { $inputStream.CopyTo($output) } finally { $inputStream.Dispose() }
        }
    } finally { $output.Dispose() }
    if ((Get-FileHash -LiteralPath $temp -Algorithm SHA256).Hash -ine $expected) {
        throw 'Combined ZIP checksum differs. Download all parts again.'
    }
    [IO.File]::Move($temp, $zipPath)
    Write-Output "SHA-256 verified: $zipPath"
} finally {
    if (Test-Path -LiteralPath $temp) { Remove-Item -LiteralPath $temp }
}
