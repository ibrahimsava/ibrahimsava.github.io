# Exporte cv.html en CV.pdf avec Chrome sans interface graphique.
# Usage : powershell -ExecutionPolicy Bypass -File tools\make_cv.ps1

$root = Split-Path -Parent $PSScriptRoot
$src = Join-Path $root 'cv.html'
$out = Join-Path $root 'CV.pdf'

$chrome = @(
  "$env:ProgramFiles\Google\Chrome\Application\chrome.exe",
  "${env:ProgramFiles(x86)}\Google\Chrome\Application\chrome.exe",
  "$env:ProgramFiles\Microsoft\Edge\Application\msedge.exe"
) | Where-Object { Test-Path $_ } | Select-Object -First 1

if (-not $chrome) { Write-Error 'Chrome ou Edge introuvable.'; exit 1 }
if (-not (Test-Path $src)) { Write-Error "cv.html introuvable : $src"; exit 1 }

$uri = 'file:///' + ($src -replace '\\', '/')
& $chrome --headless=new --disable-gpu --no-pdf-header-footer --print-to-pdf-no-header `
  --virtual-time-budget=6000 --print-to-pdf="$out" $uri | Out-Null

if (Test-Path $out) {
  '{0} ecrit ({1} Ko)' -f $out, [int]((Get-Item $out).Length / 1KB)
} else {
  Write-Error "Echec de l'export."
  exit 1
}
