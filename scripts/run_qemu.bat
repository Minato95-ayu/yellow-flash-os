@echo off
setlocal enabledelayedexpansion
title Yellow-Flash OS - Minato Namikaze Amnesic Runtime
cd /d "%~dp0.."

echo =======================================================
echo   LAUNCHING YELLOW-FLASH OS (MINATO NAMIKAZE EDITION)
echo   Target: 100%% Amnesic RAM Runtime (No Disk Touched)
echo =======================================================

set "ROOT_DIR=%CD%"
set "QEMU_DIR=%ROOT_DIR%\qemu"

if not exist "%QEMU_DIR%\qemu-system-x86_64.exe" (
    echo [!] Portable QEMU not found at %QEMU_DIR%
    pause
    exit /b 1
)

echo [*] Booting Yellow-Flash OS in terminal console...
cd /d "%QEMU_DIR%"
qemu-system-x86_64.exe -accel whpx -accel tcg -m 512M -kernel "..\output\vmlinuz" -initrd "..\output\initramfs.cpio.gz" -append "console=tty0 console=ttyS0 panic=-1" -serial mon:stdio -vga std -name YellowFlashOS

exit /b 0
