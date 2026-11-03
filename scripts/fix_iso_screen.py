# -*- coding: utf-8 -*-
"""
Fix for QEMU Graphical Screen Display in Yellow-Flash OS.
Root Cause:
1. limine.conf had `console=tty0 console=ttyS0 quiet` where ttyS0 was last.
   In Linux kernel convention, the LAST console argument becomes /dev/console.
   Therefore, /init attached to /dev/ttyS0 (serial port), leaving the graphical VGA screen (tty0) blank.
2. `quiet` suppressed kernel messages.
3. Without `textmode: yes`, Limine set a high-resolution GOP framebuffer that the minimal virt kernel didn't drive.

Fix:
1. In limine.conf: set `cmdline: console=ttyS0 console=tty0` so `tty0` (VGA screen) is the primary interactive console!
2. Set `textmode: yes` so standard crisp VGA text mode is preserved.
3. Rebuild the ISO and take a test screendump to verify the screen renders.
"""

import os
import re
import subprocess
import time

BUILD_ISO_SCRIPT = r"d:\yellow-flash\scripts\build_iso.py"

with open(BUILD_ISO_SCRIPT, "r", encoding="utf-8") as f:
    text = f.read()

old_conf_pattern = re.compile(r'limine_conf = """[\s\S]*?"""', re.DOTALL)
new_conf = '''limine_conf = """timeout: 1
default_entry: 1

/Yellow-Flash OS (Minato Namikaze Edition - Live Console)
    protocol: linux
    kernel_path: boot():/boot/vmlinuz
    module_path: boot():/boot/initramfs.cpio.gz
    cmdline: console=ttyS0 console=tty0
    textmode: yes

/Yellow-Flash OS (Automated Benchmark Suite)
    protocol: linux
    kernel_path: boot():/boot/vmlinuz
    module_path: boot():/boot/initramfs.cpio.gz
    cmdline: console=ttyS0 console=tty0 test_mode=1
    textmode: yes

/Yellow-Flash OS (Verbose Recovery Mode)
    protocol: linux
    kernel_path: boot():/boot/vmlinuz
    module_path: boot():/boot/initramfs.cpio.gz
    cmdline: console=ttyS0 console=tty0 earlyprintk=vga loglevel=7
    textmode: yes
"""'''

text = old_conf_pattern.sub(new_conf, text)

with open(BUILD_ISO_SCRIPT, "w", encoding="utf-8") as f:
    f.write(text)

print("[+] Updated build_iso.py with console=tty0 primary and textmode: yes")

# Rebuild ISO
subprocess.run(["python", BUILD_ISO_SCRIPT], check=True)
print("[+] ISO Rebuilt.")

# Boot QEMU and capture screendump
ppm_path = r"d:\yellow-flash\output\gui_screen.ppm"
qemu_exe = r"d:\yellow-flash\qemu\qemu-system-x86_64.exe"
iso_path = r"d:\yellow-flash\output\yellow-flash-os.iso"

cmd = [
    qemu_exe,
    "-m", "512M",
    "-cdrom", iso_path,
    "-boot", "d",
    "-monitor", "stdio",
    "-vga", "std"
]

proc = subprocess.Popen(
    cmd,
    cwd=r"d:\yellow-flash\qemu",
    stdin=subprocess.PIPE,
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE,
    text=True
)

time.sleep(7)
proc.stdin.write(f"screendump {ppm_path}\nquit\n")
proc.stdin.flush()
stdout, stderr = proc.communicate(timeout=5)

with open(ppm_path, "rb") as f:
    header = f.readline()
    line = f.readline()
    while line.startswith(b"#"):
        line = f.readline()
    dims = line.split()
    maxval = f.readline()
    data = f.read()

non_zero = sum(1 for b in data if b > 0)
print(f"[+] Screen Capture -> Dims: {dims}, non-zero bytes: {non_zero}")

# Convert to PNG for inspection
from PIL import Image
im = Image.open(ppm_path)
png_path = r"d:\yellow-flash\output\gui_screen.png"
im.save(png_path)
print(f"[+] Saved {png_path} ({im.size})")
