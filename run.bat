@echo off
setlocal enabledelayedexpansion
title Yellow-Flash OS (Minato Namikaze Edition)
cd /d "%~dp0"

echo ===================================================================
echo     YELLOW-FLASH OS: MINATO NAMIKAZE HYPER-SPEED EDITION
echo     100%% Amnesic Volatile RAM  ^|  Zero Disk Trace  ^|  AAYU Engine
echo ===================================================================
echo.
echo [*] Initializing portable hypervisor...
echo [*] Launching sovereign Yellow-Flash OS GUI console...
echo.

set "QEMU_EXE=%~dp0qemu\qemu-system-x86_64w.exe"
set "KERNEL_IMG=%~dp0output\vmlinuz"
set "INITRD_IMG=%~dp0output\initramfs.cpio.gz"

if not exist "%QEMU_EXE%" (
    echo [ERROR] QEMU executable not found at: %QEMU_EXE%
    pause
    exit /b 1
)

if not exist "%KERNEL_IMG%" (
    echo [ERROR] Kernel image not found at: %KERNEL_IMG%
    pause
    exit /b 1
)

if not exist "%INITRD_IMG%" (
    echo [ERROR] Initramfs image not found at: %INITRD_IMG%
    pause
    exit /b 1
)

cd /d "%~dp0qemu"
start "" "%QEMU_EXE%" -accel whpx -accel tcg -m 512M -nic user,model=virtio-net-pci -kernel "%KERNEL_IMG%" -initrd "%INITRD_IMG%" -append "console=ttyS0 console=tty0 panic=-1" -name "YellowFlashOS" -vga std

echo [OK] Yellow-Flash OS is now running sovereignly in its own window!
ping 127.0.0.1 -n 2 >nul
exit /b 0
