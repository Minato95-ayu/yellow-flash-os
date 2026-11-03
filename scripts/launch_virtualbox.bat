@echo off
setlocal
echo ==============================================================
echo     AUTOMATED YELLOW-FLASH OS VIRTUALBOX PROVISIONER
echo ==============================================================

set VBOX="C:\Program Files\Oracle\VirtualBox\VBoxManage.exe"
set ISO="d:\yellow-flash\output\yellow-flash-os.iso"
set VM_NAME=Yellow-Flash-OS

if not exist %VBOX% (
    echo [!] VirtualBox not detected at %VBOX%
    echo [*] Attempting automated silent installation via winget...
    winget install Oracle.VirtualBox --accept-package-agreements --accept-source-agreements --silent
    timeout /t 5 >nul
)

if not exist %VBOX% (
    echo [!] Please click 'Yes' if Windows asks for administrator permission.
    echo [*] Downloading VirtualBox installer directly...
    powershell -Command "Invoke-WebRequest -Uri 'https://download.virtualbox.org/virtualbox/7.2.22/VirtualBox-7.2.22-175245-Win.exe' -OutFile 'd:\yellow-flash\VirtualBox-Setup.exe'"
    start "" /wait d:\yellow-flash\VirtualBox-Setup.exe --silent
)

if exist %VBOX% (
    echo [+] VirtualBox engine detected!
    echo [*] Checking if %VM_NAME% already exists...
    %VBOX% unregistervm "%VM_NAME%" --delete >nul 2>nul
    
    echo [*] Creating Yellow-Flash VM (512MB RAM, Zero Disk)...
    %VBOX% createvm --name "%VM_NAME%" --ostype "Linux26_64" --register
    %VBOX% modifyvm "%VM_NAME%" --memory 512 --vram 16 --boot1 dvd --boot2 none --boot3 none --boot4 none --graphicscontroller vmsvga
    %VBOX% storagectl "%VM_NAME%" --name "IDE Controller" --add ide
    %VBOX% storageattach "%VM_NAME%" --storagectl "IDE Controller" --port 0 --device 0 --type dvddrive --medium %ISO%
    
    echo [+] VM Created successfully!
    echo [⚡] Launching Yellow-Flash OS on your screen now...
    %VBOX% startvm "%VM_NAME%"
) else (
    echo [!] VirtualBox installation requires clicking 'Yes' on the Windows permission prompt.
)

pause
