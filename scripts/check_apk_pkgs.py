import urllib.request
import re

url = "https://dl-cdn.alpinelinux.org/alpine/latest-stable/main/x86_64/"
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
try:
    html = urllib.request.urlopen(req).read().decode('utf-8')
    iptables_pkgs = re.findall(r'href="([^"]*iptables[^"]*\.apk)"', html)
    print("Found iptables packages:", iptables_pkgs[:5])
    nft_pkgs = re.findall(r'href="([^"]*nftables[^"]*\.apk)"', html)
    print("Found nftables packages:", nft_pkgs[:5])
except Exception as e:
    print("Error:", e)
