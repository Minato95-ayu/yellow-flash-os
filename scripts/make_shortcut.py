import os
import subprocess

vbs_path = r"d:\yellow-flash\scripts\create_shortcut.vbs"
vbs_content = r"""
Set oWS = WScript.CreateObject("WScript.Shell")
sLink = "C:\Users\Miinato\Desktop\Yellow-Flash OS.lnk"
Set oLink = oWS.CreateShortcut(sLink)
oLink.TargetPath = "d:\yellow-flash\run.bat"
oLink.WorkingDirectory = "d:\yellow-flash"
oLink.Description = "Launch Yellow-Flash OS (Minato Namikaze Edition)"
oLink.Save
"""

with open(vbs_path, "w", encoding="utf-8") as f:
    f.write(vbs_content)

subprocess.run(["cscript", "//nologo", vbs_path], check=True)
desktop_lnk = r"C:\Users\Miinato\Desktop\Yellow-Flash OS.lnk"
print("Desktop shortcut exists:", os.path.exists(desktop_lnk))
