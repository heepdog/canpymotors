# Helper function to check for Administrator privileges
function Test-IsAdmin {
    $identity = [Security.Principal.WindowsIdentity]::GetCurrent()
    $principal = [Security.Principal.WindowsPrincipal]$identity
    return $principal.IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)
}

# 1. Safely look for the device
$match = usbipd.exe list | Select-String "1d50:606f"

if ($match) {
    $line = $match.ToString().Trim()
    $usbdev = $line.Split()[0]

    # 2. Only run 'bind' if the device is not already Shared or Attached
    if ($line -notmatch "Shared|Attached") {
        if (-not (Test-IsAdmin)) {
            Write-Host "Error: Device $usbdev is not bound yet. Please re-run this script as Administrator once to bind it." -ForegroundColor Red
            exit 1
        }
        
        Write-Host "Binding device $usbdev..." -ForegroundColor Cyan
        usbipd.exe bind --busid $usbdev
        if ($LASTEXITCODE -ne 0) {
            Write-Host "Error: Failed to bind device $usbdev." -ForegroundColor Red
            exit 1
        }
    }

    # 3. Attach to WSL (does not require Admin once bound)
    Write-Host "Attaching device $usbdev to WSL..." -ForegroundColor Cyan
    usbipd.exe attach --wsl --busid $usbdev
    if ($LASTEXITCODE -ne 0) {
        Write-Host "Error: Failed to attach device. Ensure a WSL 2 session is actively running." -ForegroundColor Red
        exit 1
    }
} else {
    Write-Host "Device 1d50:606f not found." -ForegroundColor Yellow
}

start-sleep -Seconds 1

wsl.exe -u root ip link set can0 up type can bitrate 500000

