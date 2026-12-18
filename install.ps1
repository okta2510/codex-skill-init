# Run from PowerShell. Python 3.8+ must already be installed.
$ErrorActionPreference = 'Stop'
$installer = Join-Path $PSScriptRoot 'install.py'
if (Get-Command py -ErrorAction SilentlyContinue) {
    & py -3 $installer @args
} elseif (Get-Command python -ErrorAction SilentlyContinue) {
    & python $installer @args
} else {
    Write-Error 'Python 3.8+ is required.'
    exit 1
}
exit $LASTEXITCODE
