import tarfile
import struct

dest = r"d:\yellow-flash\rootfs\iptables.apk"
with tarfile.open(dest, "r:gz") as tar:
    f = tar.extractfile("usr/sbin/xtables-nft-multi")
    elf = f.read()
    
# Find strings ending with .so
import re
sos = re.findall(rb'[a-zA-Z0-9_\-\.]+\.so[0-9\.]*', elf)
unique_sos = sorted(list(set(s.decode('ascii', errors='ignore') for s in sos if s.startswith(b'lib'))))
print("Shared libraries referenced:", unique_sos)
