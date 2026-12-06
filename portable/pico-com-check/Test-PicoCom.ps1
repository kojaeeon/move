[CmdletBinding()]
param([string]$Port)
$ErrorActionPreference = 'Stop'
if ($env:OS -ne 'Windows_NT') {
    Write-Host 'Windows only.'
    exit 4
}
try {
    $ports = @([System.IO.Ports.SerialPort]::GetPortNames() | Sort-Object -Unique)
} catch {
    Write-Host ("LIST_ERROR: " + $_.Exception.GetBaseException().Message)
    exit 4
}
if ($ports.Count -eq 0) {
    Write-Host 'NO_PORTS: Windows did not enumerate any COM ports.'
    exit 2
}
Write-Host ("COM ports: " + ($ports -join ', '))
if (-not $Port) { exit 0 }
$Port = $Port.Trim().ToUpperInvariant()
if ($Port -notmatch '^COM[1-9][0-9]*$') {
    Write-Host 'INVALID: use a name such as COM5.'
    exit 4
}
if ($ports -notcontains $Port) {
    Write-Host "NOT_LISTED: $Port was not enumerated."
    exit 2
}
$serial = $null
try {
    $serial = [System.IO.Ports.SerialPort]::new($Port, 9600)
    $serial.DtrEnable = $false
    $serial.RtsEnable = $false
    $serial.Open()
    Write-Host "OPEN_OK: $Port opened. No serial data was read or sent."
    exit 0
} catch {
    $cause = $_.Exception.GetBaseException()
    if ($cause -is [System.UnauthorizedAccessException]) {
        Write-Host "ACCESS_DENIED_OR_BUSY: $Port. Policy, permissions, or another app may be responsible."
    } else {
        Write-Host ("OPEN_FAILED: {0}: {1}" -f $Port, $cause.Message)
    }
    exit 3
} finally {
    if ($null -ne $serial) { $serial.Dispose() }
}
