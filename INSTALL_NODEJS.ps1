# Install Node.js and pnpm
Write-Host "========================================" -ForegroundColor Cyan
Write-Host " Installing Node.js + npm + pnpm" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Check if running as administrator
$isAdmin = ([Security.Principal.WindowsPrincipal] [Security.Principal.WindowsIdentity]::GetCurrent()).IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)

if (-not $isAdmin) {
    Write-Host "ERROR: This script needs to run as Administrator!" -ForegroundColor Red
    Write-Host ""
    Write-Host "Right-click this file and select 'Run as Administrator'" -ForegroundColor Yellow
    Write-Host ""
    pause
    exit
}

Write-Host "[1/3] Downloading Node.js installer..." -ForegroundColor Green

$nodeUrl = "https://nodejs.org/dist/v20.11.0/node-v20.11.0-x64.msi"
$installerPath = "$env:TEMP\nodejs-installer.msi"

try {
    Invoke-WebRequest -Uri $nodeUrl -OutFile $installerPath
    Write-Host "✓ Download complete!" -ForegroundColor Green
    Write-Host ""
} catch {
    Write-Host "✗ Download failed: $_" -ForegroundColor Red
    pause
    exit
}

Write-Host "[2/3] Installing Node.js (this may take 2-3 minutes)..." -ForegroundColor Green

try {
    Start-Process msiexec.exe -ArgumentList "/i `"$installerPath`" /quiet /norestart" -Wait -NoNewWindow
    Write-Host "✓ Node.js installed!" -ForegroundColor Green
    Write-Host ""
} catch {
    Write-Host "✗ Installation failed: $_" -ForegroundColor Red
    pause
    exit
}

# Refresh environment variables
$env:Path = [System.Environment]::GetEnvironmentVariable("Path","Machine") + ";" + [System.Environment]::GetEnvironmentVariable("Path","User")

Write-Host "[3/3] Installing pnpm..." -ForegroundColor Green

try {
    npm install -g pnpm
    Write-Host "✓ pnpm installed!" -ForegroundColor Green
    Write-Host ""
} catch {
    Write-Host "⚠ pnpm installation failed, but npm is available" -ForegroundColor Yellow
    Write-Host ""
}

Write-Host "========================================" -ForegroundColor Cyan
Write-Host " INSTALLATION COMPLETE!" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Installed versions:" -ForegroundColor Yellow
node --version
npm --version
pnpm --version 2>$null

Write-Host ""
Write-Host "NEXT STEPS:" -ForegroundColor Cyan
Write-Host "1. Close this window" -ForegroundColor White
Write-Host "2. Close VS Code completely" -ForegroundColor White
Write-Host "3. Reopen VS Code" -ForegroundColor White
Write-Host "4. Run: npm install && npm start" -ForegroundColor White
Write-Host ""

# Clean up
Remove-Item $installerPath -ErrorAction SilentlyContinue

pause
