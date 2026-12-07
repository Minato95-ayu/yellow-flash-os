# ⚡ Yellow-Flash OS
### *Sovereign Amnesic Live Micro-OS (Minato Namikaze Edition)*

<p align="left">
  <img src="https://img.shields.io/badge/Architecture-x86__64_Bare--Metal-yellow.svg?style=for-the-badge" alt="x86_64" />
  <img src="https://img.shields.io/badge/Storage-100%25_Volatile_RAM-brightgreen.svg?style=for-the-badge" alt="Volatile RAM" />
  <img src="https://img.shields.io/badge/Persistence-Zero_Disk_Trace-red.svg?style=for-the-badge" alt="Zero Trace" />
  <img src="https://img.shields.io/badge/Engine-AAYU_Silicon_SDK-blue.svg?style=for-the-badge" alt="AAYU Engine" />
</p>

---

## ⚡ Overview

**Yellow-Flash OS** is a hyper-speed, sovereign, amnesic live operating system built for privacy, zero forensic footprint, and high-performance bare-metal computing:

* **100% Volatile RAM Execution:** Boots entirely into system memory. No writes are ever committed to the host hard drive.
* **Zero Disk Trace (Anti-Forensics):** When power is terminated, all running state and ephemeral data evaporate completely.
* **Integrated AAYU Silicon Engine:** Ships with the native AAYU language runtime embedded directly into the root filesystem (`rootfs`).
* **Instant Hypervisor Emulation:** One-click launch on Windows via hardware-accelerated WHPX/TCG QEMU hypervisor, or flashable directly to a bootable USB stick.

---

## 🚀 Quickstart: Booting Yellow-Flash OS

### 1. Launch in Hypervisor (Windows)
Double-click `run.bat` or run in PowerShell:

```powershell
.\run.bat
```

* Launches an isolated x86_64 virtual machine with 512 MB volatile memory and virtio PCI networking.

### 2. Flash to Bare-Metal USB
To create a physical bootable USB drive:

```powershell
.\Flash-To-USB.bat
```

---

## 📂 Architecture & Directory Structure

```
yellow-flash/
├── aayu-sdk/          # Embedded AAYU language compiler & runtime
├── iso_root/          # Live ISO filesystem hierarchy & Limine bootloader configs
├── rootfs/            # Minimal initramfs root filesystem with Busybox & utilities
├── scripts/           # Kernel build and packaging scripts
├── Flash-To-USB.bat   # Script to write live image to physical USB
└── run.bat            # Hardware-accelerated launch script
```

---

## 📜 License & Author

- **Author:** Ayush Kaushik ([@Minato95-ayu](https://github.com/Minato95-ayu))
- **Inspiration:** The Yellow Flash of the Leaf (Minato Namikaze) — Instantaneous Teleportation & Zero Trace.
