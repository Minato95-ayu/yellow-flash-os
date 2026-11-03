
Set oWS = WScript.CreateObject("WScript.Shell")
sLink = "C:\Users\Miinato\Desktop\Yellow-Flash OS.lnk"
Set oLink = oWS.CreateShortcut(sLink)
oLink.TargetPath = "d:\yellow-flash\run.bat"
oLink.WorkingDirectory = "d:\yellow-flash"
oLink.Description = "Launch Yellow-Flash OS (Minato Namikaze Edition)"
oLink.Save
