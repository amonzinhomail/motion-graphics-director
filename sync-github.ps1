param(
  [string]$Message = "chore(plugin): update motion-graphics-director"
)

Set-Location $PSScriptRoot
git add -A
$status = git status --porcelain
if ([string]::IsNullOrWhiteSpace($status)) {
  Write-Host "Nenhuma alteracao pendente para enviar."
  exit 0
}
git commit -m $Message
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
git push origin main
exit $LASTEXITCODE
