import urllib.request
import json

api_url = "https://api.github.com/repos/limine-bootloader/limine/releases/latest"
req = urllib.request.Request(api_url, headers={'User-Agent': 'Mozilla/5.0'})
try:
    with urllib.request.urlopen(req) as resp:
        data = json.loads(resp.read().decode('utf-8'))
        tag = data.get('tag_name')
        print("Latest Limine tag:", tag)
        assets = [a['browser_download_url'] for a in data.get('assets', [])]
        print("Assets:", assets[:3])
except Exception as e:
    print("Error:", e)
