# -*- coding: utf-8 -*-
import subprocess
import time
import os

BUILD_ISO = r"d:\yellow-flash\scripts\build_iso.py"
with open(BUILD_ISO, "r", encoding="utf-8") as f:
    text = f.read()

import re
old_conf_pattern = re.compile(r'limine_conf = """[\s\S]*?"""', re.DOTALL)
new_conf = '''limine_conf = """timeout: 1
default_entry: 1

/Yellow-Flash OS (Minato Namikaze Edition - Live Console)
    protocol: linux
    kernel_path: boot():/boot/vmlinuz
    module_path: boot():/boot/initramfs.cpio.gz
    cmdline: console=tty0 console=ttyS0 panic=0 intel_iommu=off amd_iommu=off
    textmode: yes

/Yellow-Flash OS (Automated Benchmark Suite)
    protocol: linux
    kernel_path: boot():/boot/vmlinuz
    module_path: boot():/boot/initramfs.cpio.gz
    cmdline: console=tty0 console=ttyS0 test_mode=1 panic=0 intel_iommu=off amd_iommu=off
    textmode: yes
"""'''

text = old_conf_pattern.sub(new_conf, text)
with open(BUILD_ISO, "w", encoding="utf-8") as f:
    f.write(text)

subprocess.run(["python", BUILD_ISO], check=True)

ppm_path = r"d:\yellow-flash\output\direct_boot_check.ppm"
cmd = [
    r"d:\yellow-flash\qemu\qemu-system-x86_64.exe",
    "-m", "512M",
    "-cdrom", r"d:\yellow-flash\output\yellow-flash-os.iso",
    "-boot", "d",
    "-monitor", "stdio",
    "-vga", "std"
]

print("[*] Launching QEMU ISO boot...")
proc = subprocess.Popen(cmd, cwd=r"d:\yellow-flash\qemu", stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
time.sleep(12)
proc.stdin.write(f"screendump {ppm_path}\nquit\n")
proc.stdin.flush()
stdout, _ = proc.communicate(timeout=5)

from PIL import Image
im = Image.open(ppm_path)
print(f"[+] Screen size: {im.size}")
im.save(r"d:\yellow-flash\output\direct_boot_check.png")
points = [(x, y) for y in range(im.height) for x in range(im.width) if im.getpixel((x, y))[0] > 50]
print(f"[+] Non-black pixels: {len(points)}")
