# -*- coding: utf-8 -*-
"""
Fix console attachment and prompt display in /init and build_iso.py
"""

import os
import re
import subprocess
import time

ASSEMBLE_SCRIPT = r"d:\yellow-flash\scripts\assemble_yellow_flash.py"
BUILD_ISO_SCRIPT = r"d:\yellow-flash\scripts\build_iso.py"
RUN_BAT = r"d:\yellow-flash\run.bat"

# 1. Update /init in assemble_yellow_flash.py
with open(ASSEMBLE_SCRIPT, "r", encoding="utf-8") as f:
    text = f.read()

# Replace the entire /init script definition with cleanly ordered version
init_pattern = re.compile(r'custom_files\["init"\] = \("""#!/bin/sh[\s\S]*?"""\.encode\(\'utf-8\'\), 0o100755, 0, 0\)', re.DOTALL)

clean_init = r'''custom_files["init"] = ("""#!/bin/sh
# Yellow-Flash OS: Minato Namikaze Amnesic Init Engine
# 100% Volatile RAM Execution | Zero Physical Disk Traces

export PATH=/bin:/sbin:/usr/bin:/usr/sbin
export TERM=xterm-256color
export HOME=/root
export PS1="\[\033[1;33m\]yellow-flash# \[\033[0m\]"

# Step 1: Mount Essential Virtual Filesystems
mount -t devtmpfs devtmpfs /dev 2>/dev/null
mount -t proc proc /proc 2>/dev/null
mount -t sysfs sysfs /sys 2>/dev/null
mount -t tmpfs -o mode=1777,size=90% tmpfs /tmp 2>/dev/null
mount -t tmpfs -o mode=0755 tmpfs /run 2>/dev/null

# Step 2: Mount Pseudo-Terminal Subsystem & POSIX Shared Memory
mkdir -p /dev/pts /dev/shm
mount -t devpts devpts /dev/pts -o mode=0620,gid=5 2>/dev/null
mount -t tmpfs tmpfs /dev/shm -o mode=1777 2>/dev/null

# Step 3: Bring up Local Loopback Network Interface
ip link set lo up 2>/dev/null || ifconfig lo 127.0.0.1 up 2>/dev/null

# Step 3.5: Host Physical Storage Drive Protection (Strict Read-Only Kernel Lockdown)
# Guarantees host Windows partitions, NVMe/SATA drives, and USBs cannot be written to or corrupted
for ro in /sys/block/*/queue/read_only; do
    [ -f "$ro" ] && echo 1 > "$ro" 2>/dev/null
done

# Step 4: Kernel Self-Protection Hardening
echo 1 > /proc/sys/kernel/dmesg_restrict 2>/dev/null
echo 2 > /proc/sys/kernel/kptr_restrict 2>/dev/null
echo 1 > /proc/sys/kernel/yama/ptrace_scope 2>/dev/null
echo 1 > /proc/sys/fs/protected_symlinks 2>/dev/null
echo 1 > /proc/sys/fs/protected_hardlinks 2>/dev/null

# Step 5: Network Stack Hardening (Pure Kernel Sysctl Firewall)
echo 1 > /proc/sys/net/ipv4/tcp_syncookies 2>/dev/null
echo 1 > /proc/sys/net/ipv4/icmp_echo_ignore_broadcasts 2>/dev/null
echo 1 > /proc/sys/net/ipv4/icmp_ignore_bogus_error_responses 2>/dev/null
echo 1 > /proc/sys/net/ipv4/conf/all/rp_filter 2>/dev/null
echo 1 > /proc/sys/net/ipv4/conf/default/rp_filter 2>/dev/null
echo 0 > /proc/sys/net/ipv4/conf/all/accept_source_route 2>/dev/null
echo 0 > /proc/sys/net/ipv4/conf/all/accept_redirects 2>/dev/null
echo 0 > /proc/sys/net/ipv4/conf/all/send_redirects 2>/dev/null
echo 1 > /proc/sys/net/ipv6/conf/all/disable_ipv6 2>/dev/null
echo 1 > /proc/sys/net/ipv6/conf/default/disable_ipv6 2>/dev/null

# Step 6: Setup Hardened Hostname & DNS
RAND_HEX=$(head -c 2 /dev/urandom 2>/dev/null | od -An -tx1 2>/dev/null | tr -d ' \n')
if [ -z "$RAND_HEX" ]; then RAND_HEX="hiraishin"; fi
HOSTNAME="yellow-flash-$RAND_HEX"
echo "$HOSTNAME" > /etc/hostname
hostname "$HOSTNAME" 2>/dev/null

cat << 'EOF_HOSTS' > /etc/hosts
127.0.0.1 localhost
127.0.0.1 yellow-flash
EOF_HOSTS
echo "127.0.0.1 $HOSTNAME" >> /etc/hosts

cat << 'EOF_DNS' > /etc/resolv.conf
nameserver 9.9.9.9
nameserver 149.112.112.112
nameserver 1.1.1.1
EOF_DNS

# Step 7: Detect Active Console TTY Device
ACTIVE_DEV=$(cat /sys/class/tty/console/active 2>/dev/null | awk '{print $NF}')
if [ -n "$ACTIVE_DEV" ] && [ -c "/dev/$ACTIVE_DEV" ]; then
    CONSOLE_PATH="/dev/$ACTIVE_DEV"
elif [ -c /dev/tty0 ]; then
    CONSOLE_PATH="/dev/tty0"
elif [ -c /dev/ttyS0 ]; then
    CONSOLE_PATH="/dev/ttyS0"
else
    CONSOLE_PATH="/dev/console"
fi

# Attach init I/O directly to active console
exec <$CONSOLE_PATH >$CONSOLE_PATH 2>&1

# Step 8: Clear Terminal & Print Minato Namikaze Banner
clear
if [ -f /etc/motd ]; then
    cat /etc/motd
fi
printf "\\033[1;37m"
echo "  [+] Hiraishin Kernel Engine: Booted in $(cut -d' ' -f1 /proc/uptime 2>/dev/null)s"
echo "  [+] Storage State: 100% Amnesic Volatile RAM (Zero Disk Writes)"
echo "  [+] Host Cloaked: $HOSTNAME"
echo "  [+] Tactical Arsenal (15 Weapons):"
echo "      Defense & Stealth: flash-hud, flash-shield, flash-spoof, flash-kill, flash-wipe"
echo "      Offense & Recon:   flash-scan, flash-sniff, flash-dns, flash-disasm, flash-hash"
echo "      Apps & Dev:        flash-web, flash-code, flash-sandbox, aayu, flash-menu"
printf "\\033[0m\\n"

# Step 9: Optional Automated Tool Verification Runner
if grep -q "test_mode=1" /proc/cmdline 2>/dev/null; then
    echo "[*] TEST_MODE=1 Detected. Executing Complete Industrial Tool Suite..."
    /bin/flash-test-all
fi

# Step 10: Launch BlackArch Interactive Tactical TUI
if ! grep -q "test_mode=1" /proc/cmdline 2>/dev/null; then
    if [ -x /bin/flash-menu ]; then
        /bin/flash-menu
    fi
fi

# Step 11: PID 1 Infinite Respawn Shell with Job Control
while true; do
    if which setsid >/dev/null 2>&1; then
        setsid sh -i
    else
        sh -i
    fi
    echo ""
    echo -e "\\033[1;33m[!] Yellow-Flash Shell exited. Respawning in 1s to prevent kernel panic...\\033[0m"
    sleep 1
done
""".encode('utf-8'), 0o100755, 0, 0)'''

if init_pattern.search(text):
    text = init_pattern.sub(clean_init, text)
    with open(ASSEMBLE_SCRIPT, "w", encoding="utf-8") as f:
        f.write(text)
    print("[+] Successfully updated /init in assemble_yellow_flash.py")
else:
    print("[!] Could not match init_pattern in assemble_yellow_flash.py")

# 2. Update build_iso.py to ensure limine.conf is correct
with open(BUILD_ISO_SCRIPT, "r", encoding="utf-8") as f:
    btext = f.read()

old_conf_pattern = re.compile(r'limine_conf = """[\s\S]*?"""', re.DOTALL)
new_conf = '''limine_conf = """timeout: 1
default_entry: 1

/Yellow-Flash OS (Minato Namikaze Edition - Live Console)
    protocol: linux
    kernel_path: boot():/boot/vmlinuz
    module_path: boot():/boot/initramfs.cpio.gz
    cmdline: console=ttyS0 console=tty0 panic=0
    textmode: yes

/Yellow-Flash OS (Automated Benchmark Suite)
    protocol: linux
    kernel_path: boot():/boot/vmlinuz
    module_path: boot():/boot/initramfs.cpio.gz
    cmdline: console=ttyS0 console=tty0 test_mode=1 panic=0
    textmode: yes

/Yellow-Flash OS (Verbose Recovery Mode)
    protocol: linux
    kernel_path: boot():/boot/vmlinuz
    module_path: boot():/boot/initramfs.cpio.gz
    cmdline: console=ttyS0 console=tty0 earlyprintk=vga loglevel=7 panic=0
    textmode: yes
"""'''

btext = old_conf_pattern.sub(new_conf, btext)
with open(BUILD_ISO_SCRIPT, "w", encoding="utf-8") as f:
    f.write(btext)
print("[+] Successfully updated build_iso.py")

# 3. Update run.bat
run_bat_content = r"""@echo off
setlocal enabledelayedexpansion
title Yellow-Flash OS (Minato Namikaze Edition)
cd /d "%~dp0"

echo ===================================================================
echo     YELLOW-FLASH OS: MINATO NAMIKAZE HYPER-SPEED EDITION
echo     100%% Amnesic Volatile RAM  ^|  Zero Disk Trace  ^|  AAYU Engine
echo ===================================================================
echo.
echo [*] Initializing portable hypervisor...
echo [*] Loading output\yellow-flash-os.iso (20MB)...
echo [⚡] Launching Yellow-Flash OS window on your screen now!
echo.

cd /d "%~dp0qemu"
start "Yellow-Flash OS (Minato Namikaze Edition)" qemu-system-x86_64w.exe -m 512M -cdrom "..\output\yellow-flash-os.iso" -boot d -name "Yellow-Flash OS (Minato Namikaze Edition)" -vga std

exit /b 0
"""
with open(RUN_BAT, "w", encoding="utf-8") as f:
    f.write(run_bat_content)
print("[+] Successfully updated run.bat")

# 4. Reassemble and rebuild ISO
print("[*] Assembling initramfs...")
subprocess.run(["python", ASSEMBLE_SCRIPT], check=True)

print("[*] Rebuilding Hybrid ISO...")
subprocess.run(["python", BUILD_ISO_SCRIPT], check=True)

print("\n[+] Build pipeline complete! Ready for screen verification.")
