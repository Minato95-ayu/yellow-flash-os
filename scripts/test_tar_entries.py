import tarfile
import gzip
import io
import os

TAR_PATH = r"d:\yellow-flash\rootfs\alpine-minirootfs.tar.gz"

with tarfile.open(TAR_PATH, "r:gz") as tar:
    members = tar.getmembers()
    print(f"Total tar members: {len(members)}")
    syms = [m for m in members if m.issym()]
    print(f"Symlinks: {len(syms)}")
    bin_sh = [m for m in members if m.name in ('bin/sh', './bin/sh', 'usr/bin/sh')]
    print("bin/sh entries:", [(m.name, m.linkname, oct(m.mode)) for m in bin_sh])
    ld_musl = [m for m in members if 'ld-musl' in m.name]
    print("ld-musl entries:", [(m.name, m.linkname, oct(m.mode)) for m in ld_musl])
