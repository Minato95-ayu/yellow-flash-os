import gzip
import io

INITRAMFS = r"d:\yellow-flash\output\initramfs.cpio.gz"

entries = []
with gzip.open(INITRAMFS, "rb") as gz:
    while True:
        hdr_raw = gz.read(110)
        if len(hdr_raw) < 110:
            break
        magic = hdr_raw[:6].decode('ascii', errors='ignore')
        if magic != "070701":
            break
        mode = int(hdr_raw[14:22], 16)
        filesize = int(hdr_raw[54:62], 16)
        rmaj = int(hdr_raw[78:86], 16)
        rmin = int(hdr_raw[86:94], 16)
        namesize = int(hdr_raw[94:102], 16)
        
        name_pad = (4 - (110 + namesize) % 4) % 4
        name_raw = gz.read(namesize + name_pad)
        name = name_raw[:namesize-1].decode('utf-8', errors='ignore')
        
        data_pad = (4 - filesize % 4) % 4
        data = gz.read(filesize + data_pad)[:filesize]
        
        if name == "TRAILER!!!":
            break
            
        link_target = data.decode('utf-8', errors='ignore') if (mode & 0o170000) == 0o120000 else ""
        entries.append((name, oct(mode), filesize, rmaj, rmin, link_target))

print(f"Total entries in CPIO: {len(entries)}")

# 1. Device nodes check
dev_entries = [e for e in entries if e[0].startswith('dev/')]
print(f"\n[*] Static Device Nodes ({len(dev_entries)}):")
for e in dev_entries:
    print(f"    {e[0]}: mode={e[1]}, rmaj={e[3]}, rmin={e[4]}")

# 2. Shell & Linker
print("\n[*] Critical Boot Files:")
print("    bin/sh:", [e for e in entries if e[0] == 'bin/sh'])
print("    init:", [e for e in entries if e[0] == 'init'])
print("    ld-musl:", [(e[0], e[1]) for e in entries if 'ld-musl' in e[0]])

# 3. Tactical Tools & AAYU
tactical = [e for e in entries if e[0].startswith('bin/flash-') or e[0] in ('bin/aayu', 'lib/aayu/hiraishin.aayu')]
print(f"\n[*] Tactical Arsenal ({len(tactical)} entries):")
for e in tactical:
    print(f"    {e[0]}: mode={e[1]}, size={e[2]}")

# 4. Firewall & Netfilter Binaries
iptables_entries = [e for e in entries if 'iptables' in e[0] or 'xtables' in e[0] or 'libmnl' in e[0] or 'libnftnl' in e[0]]
print(f"\n[*] Firewall & Netfilter Stack ({len(iptables_entries)} entries):")
for e in iptables_entries[:12]:
    print(f"    {e[0]}: mode={e[1]}, size={e[2]}, target={e[5]}")

# 5. Busybox Applets
busybox_syms = [e for e in entries if e[5] == '/bin/busybox']
print(f"\n[*] Busybox Applets ({len(busybox_syms)} symlinks active)")
