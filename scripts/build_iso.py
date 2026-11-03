#!/usr/bin/env python3
"""
Yellow-Flash OS: Industrial Hybrid ISO Generator
Creates a Dual-Boot (UEFI 64-bit + 32-bit + Legacy BIOS MBR) Bootable ISO.
Bootable on bare-metal hardware (via USB flash drives) and all hypervisors (QEMU, VirtualBox, VMware).
"""

import os
import sys
import shutil
import urllib.request
import tarfile
import subprocess

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
WORKSPACE = os.path.dirname(SCRIPT_DIR)
OUTPUT_DIR = os.path.join(WORKSPACE, "output")
ISO_ROOT = os.path.join(WORKSPACE, "iso_root")

# Locate xorriso dynamically
XORRISO_EXE = shutil.which("xorriso")
if not XORRISO_EXE:
    if os.path.exists(r"C:\msys64\usr\bin\xorriso.exe"):
        XORRISO_EXE = r"C:\msys64\usr\bin\xorriso.exe"
    else:
        XORRISO_EXE = "xorriso"

LIMINE_URL = "https://github.com/limine-bootloader/limine/archive/refs/tags/v11.4.1-binary.tar.gz"
LIMINE_TAR = os.path.join(WORKSPACE, "limine.tar.gz")
LIMINE_DIR = os.path.join(WORKSPACE, "limine-extracted")
ISO_OUTPUT = os.path.join(OUTPUT_DIR, "yellow-flash-os.iso")

def download_limine():
    if os.path.exists(LIMINE_TAR) and os.path.getsize(LIMINE_TAR) > 1024:
        print("[*] Limine bootloader archive already cached.")
        return
    print(f"[*] Downloading Limine bootloader from {LIMINE_URL}...")
    req = urllib.request.Request(LIMINE_URL, headers={'User-Agent': 'Mozilla/5.0'})
    with urllib.request.urlopen(req) as resp, open(LIMINE_TAR, 'wb') as f:
        shutil.copyfileobj(resp, f)
    print("    [+] Limine downloaded successfully.")

def extract_limine():
    print("[*] Extracting Limine assets...")
    if os.path.exists(LIMINE_DIR):
        shutil.rmtree(LIMINE_DIR, ignore_errors=True)
    os.makedirs(LIMINE_DIR, exist_ok=True)
    with tarfile.open(LIMINE_TAR, "r:gz") as tar:
        tar.extractall(path=LIMINE_DIR)
    print("    [+] Limine extracted.")

def setup_iso_root():
    print("[*] Assembling ISO staging directory...")
    if os.path.exists(ISO_ROOT):
        shutil.rmtree(ISO_ROOT, ignore_errors=True)
        
    os.makedirs(os.path.join(ISO_ROOT, "boot", "limine"), exist_ok=True)
    os.makedirs(os.path.join(ISO_ROOT, "EFI", "BOOT"), exist_ok=True)
    
    # 1. Copy Kernel and Initramfs
    shutil.copy2(os.path.join(OUTPUT_DIR, "vmlinuz"), os.path.join(ISO_ROOT, "boot", "vmlinuz"))
    shutil.copy2(os.path.join(OUTPUT_DIR, "initramfs.cpio.gz"), os.path.join(ISO_ROOT, "boot", "initramfs.cpio.gz"))
    
    # Find limine root inside extracted dir
    subdirs = [d for d in os.listdir(LIMINE_DIR) if os.path.isdir(os.path.join(LIMINE_DIR, d))]
    l_root = os.path.join(LIMINE_DIR, subdirs[0]) if subdirs else LIMINE_DIR

    # 2. Copy Limine Bootloader binaries
    shutil.copy2(os.path.join(l_root, "limine-bios.sys"), os.path.join(ISO_ROOT, "boot", "limine", "limine-bios.sys"))
    shutil.copy2(os.path.join(l_root, "limine-bios-cd.bin"), os.path.join(ISO_ROOT, "boot", "limine", "limine-bios-cd.bin"))
    shutil.copy2(os.path.join(l_root, "limine-uefi-cd.bin"), os.path.join(ISO_ROOT, "boot", "limine", "limine-uefi-cd.bin"))
    
    # 3. UEFI Boot loaders (64-bit and 32-bit)
    shutil.copy2(os.path.join(l_root, "BOOTX64.EFI"), os.path.join(ISO_ROOT, "EFI", "BOOT", "BOOTX64.EFI"))
    shutil.copy2(os.path.join(l_root, "BOOTIA32.EFI"), os.path.join(ISO_ROOT, "EFI", "BOOT", "BOOTIA32.EFI"))
    
    # 4. Multi-Entry Limine Configuration with Debug/Recovery Mode
    limine_conf = """timeout: 1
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
    cmdline: console=tty0 console=ttyS0 test_mode=1 panic=0
    textmode: yes

/Yellow-Flash OS (Verbose Recovery Mode)
    protocol: linux
    kernel_path: boot():/boot/vmlinuz
    module_path: boot():/boot/initramfs.cpio.gz
    cmdline: console=ttyS0 console=tty0 earlyprintk=vga loglevel=7 panic=0
    textmode: yes
"""
    conf_path = os.path.join(ISO_ROOT, "boot", "limine", "limine.conf")
    with open(conf_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(limine_conf)
        
    print("    [+] ISO root tree prepared with Dual-Entry Bootloader.")
    return l_root

def to_msys(p):
    p = os.path.abspath(p)
    drive = p[0].lower()
    rest = p[3:].replace("\\", "/")
    return f"/{drive}/{rest}"

def build_iso(l_root):
    print(f"[*] Generating Hybrid ISO using Xorriso -> {ISO_OUTPUT}...")
    
    msys_iso_root = to_msys(ISO_ROOT)
    msys_iso_out = to_msys(ISO_OUTPUT)

    # Run xorriso to create the ISO
    cmd = [
        XORRISO_EXE,
        "-as", "mkisofs",
        "-b", "boot/limine/limine-bios-cd.bin",
        "-no-emul-boot", "-boot-load-size", "4", "-boot-info-table",
        "--efi-boot", "boot/limine/limine-uefi-cd.bin",
        "-efi-boot-part", "--efi-boot-image", "--protective-msdos-label",
        "-r", "-J",
        msys_iso_root,
        "-o", msys_iso_out
    ]
    
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        print("Xorriso Error:", res.stderr)
        sys.exit(1)
        
    # Install Limine BIOS MBR to the ISO to make it flashable to physical USB
    limine_exe = os.path.join(l_root, "limine.exe")
    if os.path.exists(limine_exe):
        print(f"[*] Installing Limine BIOS MBR into ISO ({limine_exe})...")
        sub_res = subprocess.run([limine_exe, "bios-install", ISO_OUTPUT], capture_output=True, text=True)
        if sub_res.returncode == 0:
            print("    [+] Limine BIOS MBR installed successfully.")
        else:
            print("    [!] MBR installation note:", sub_res.stderr)
            
    size_mb = os.path.getsize(ISO_OUTPUT) / (1024 * 1024)
    print(f"[+] INDUSTRIAL HYBRID ISO READY: {ISO_OUTPUT} ({size_mb:.2f} MB)")

def main():
    print("==================================================")
    print("   YELLOW-FLASH OS: INDUSTRIAL HYBRID ISO BUILDER ")
    print("   Dual-Boot: UEFI 64-bit + 32-bit + Legacy BIOS  ")
    print("==================================================")
    
    download_limine()
    extract_limine()
    l_root = setup_iso_root()
    build_iso(l_root)
    print("==================================================")

if __name__ == "__main__":
    main()
