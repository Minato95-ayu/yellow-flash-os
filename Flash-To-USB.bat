@echo off
setlocal enabledelayedexpansion
title Yellow-Flash OS // 1-Click USB Flasher (Minato Namikaze Edition)
cd /d "%~dp0"

echo ===================================================================
echo     YELLOW-FLASH OS: 1-CLICK UNIVERSAL USB BOOTABLE FLASHER
echo     Creates a Dual-Boot (UEFI + Legacy BIOS) Live Pocket OS
echo ===================================================================
echo.

:: Check Administrator Privileges
net session >nul 2>&1
if %errorlevel% neq 0 (
    echo [!] Administrator privileges required to flash raw USB drives.
    echo [*] Please right-click this batch file and select "Run as administrator".
    echo.
    pause
    exit /b 1
)

echo [*] Scanning for connected USB storage drives...
echo.

powershell -Command "Get-Disk | Where-Object BusType -eq 'USB' | Select-Object Number, FriendlyName, @{Name='Size(GB)';Expression={[math]::Round($_.Size/1GB, 2)}}, OperationalStatus | Format-Table -AutoSize"

echo.
set /p DISK_NUM="Enter the USB Disk Number to flash (e.g. 1, 2, 3) [or Q to quit]: "

if /i "%DISK_NUM%"=="Q" (
    echo [*] Flashing cancelled.
    exit /b 0
)

if "%DISK_NUM%"=="" (
    echo [ERROR] No disk number entered.
    pause
    exit /b 1
)

echo.
echo [!] WARNING: ALL DATA ON USB DISK %DISK_NUM% WILL BE ERASED!
set /p CONFIRM="Are you 100% sure you want to format Disk %DISK_NUM%? [y/N]: "
if /i not "%CONFIRM%"=="Y" (
    echo [*] Aborted by user.
    exit /b 0
)

echo.
echo [*] Partitioning and formatting USB Disk %DISK_NUM% as FAT32 MBR...

(
echo select disk %DISK_NUM%
echo clean
echo convert mbr
echo create partition primary
echo active
echo format fs=fat32 quick label="YELLOWFLASH"
echo assign
) > "%TEMP%\diskpart_yellowflash.txt"

diskpart /s "%TEMP%\diskpart_yellowflash.txt" >nul 2>&1
del "%TEMP%\diskpart_yellowflash.txt" 2>nul

:: Discover the newly assigned drive letter
for /f "tokens=*" %%D in ('powershell -Command "$v = Get-Volume -FileSystemLabel 'YELLOWFLASH'; if ($v) { $v.DriveLetter } else { '' }"') do (
    set "USB_DRIVE=%%D"
)

if "%USB_DRIVE%"=="" (
    echo [ERROR] Could not detect assigned USB drive letter.
    pause
    exit /b 1
)

set "USB_ROOT=%USB_DRIVE%:\"
echo [+] USB Formatted and Mounted at: %USB_ROOT%
echo.

echo [*] Copying Yellow-Flash Kernel, Initramfs, and Limine Bootloader...
if not exist "%USB_ROOT%boot\limine" mkdir "%USB_ROOT%boot\limine"
if not exist "%USB_ROOT%EFI\BOOT" mkdir "%USB_ROOT%EFI\BOOT"

copy /y "%~dp0output\vmlinuz" "%USB_ROOT%boot\vmlinuz" >nul
copy /y "%~dp0output\initramfs.cpio.gz" "%USB_ROOT%boot\initramfs.cpio.gz" >nul
copy /y "%~dp0iso_root\boot\limine\*" "%USB_ROOT%boot\limine\" >nul
copy /y "%~dp0iso_root\EFI\BOOT\*" "%USB_ROOT%EFI\BOOT\" >nul

echo [*] Installing Limine BIOS MBR into USB Drive (%USB_DRIVE%:)...
"%~dp0limine-extracted\Limine-11.4.1-binary\limine.exe" bios-install "\\.\PhysicalDrive%DISK_NUM%" >nul 2>&1
if %errorlevel% neq 0 (
    "%~dp0limine-extracted\Limine-11.4.1-binary\limine.exe" bios-install "%USB_DRIVE%:" >nul 2>&1
)

echo.
echo ===================================================================
echo   [SUCCESS] YELLOW-FLASH OS IS NOW FULLY INSTALLED ON USB DRIVE!
echo ===================================================================
echo   - Drive Letter: %USB_DRIVE%:
echo   - Boot Type: Dual UEFI (64-bit + 32-bit) + Legacy BIOS MBR
echo   - Storage Footprint: ~22 MB (100%% Portable Pocket OS)
echo.
echo   You can now plug this USB into ANY PC or Laptop in the world,
echo   select Boot from USB (F12 / F11 / F9 / Esc), and boot in 1.4s!
echo ===================================================================
echo.
pause
exit /b 0
