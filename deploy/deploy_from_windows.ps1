# Deploy 1-clique do Windows para a VPS Mu Mercedes (143.95.5.203:22022)
# Uso: powershell -ExecutionPolicy Bypass -File mu-web\deploy\deploy_from_windows.ps1

param(
    [string]$VpsIp = "143.95.5.203",
    [int]$SshPort = 22022,
    [string]$VpsUser = "root",
    [string]$RemoteDir = "/opt/mu-mercedes",
    [switch]$CleanDb
)

$ErrorActionPreference = "Stop"
$ProjectDir = (Resolve-Path "$PSScriptRoot\..").Path
$Bundle = Join-Path $env:TEMP "mu-mercedes-deploy.tar.gz"

Write-Host "=== [1/3] Empacotando mu-web (sem banco local) ===" -ForegroundColor Cyan
if (Test-Path $Bundle) { Remove-Item $Bundle -Force }

tar -czf $Bundle `
    --exclude="server/mu_web.db*" `
    --exclude="__pycache__" `
    --exclude=".venv" `
    --exclude=".git" `
    -C $ProjectDir `
    requirements.txt server client deploy README.md

$SizeMB = [math]::Round((Get-Item $Bundle).Length / 1MB, 2)
Write-Host "Pacote pronto: $SizeMB MB -> $Bundle" -ForegroundColor Green

Write-Host "=== [2/3] Enviando para $VpsUser@$VpsIp (porta $SshPort) ===" -ForegroundColor Cyan
scp -P $SshPort $Bundle "$VpsUser@${VpsIp}:/tmp/mu-mercedes-deploy.tar.gz"

Write-Host "=== [3/3] Extraindo e iniciando servidor na VPS ===" -ForegroundColor Cyan
$CleanDbCmd = if ($CleanDb) { "rm -rf /opt/mu-mercedes-data" } else { "true" }
$RemoteCmd = @"
set -e
systemctl stop muweb 2>/dev/null || true
rm -rf $RemoteDir
mkdir -p $RemoteDir
$CleanDbCmd
tar -xzf /tmp/mu-mercedes-deploy.tar.gz -C $RemoteDir
rm -f /tmp/mu-mercedes-deploy.tar.gz
sed -i 's/\r$//' $RemoteDir/deploy/install_vps.sh
chmod +x $RemoteDir/deploy/install_vps.sh
SSH_PORT=$SshPort $RemoteDir/deploy/install_vps.sh
"@

ssh -p $SshPort "$VpsUser@$VpsIp" $RemoteCmd

Remove-Item $Bundle -Force -ErrorAction SilentlyContinue
Write-Host "`nPRONTO! Abra no navegador: http://$VpsIp" -ForegroundColor Yellow
