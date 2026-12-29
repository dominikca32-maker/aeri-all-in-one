"""Starts the unpacked package with its own Start script on a hidden desktop, beside anything that
runs here: python local.py <unpacked folder>. Aeri gets its own profile (the package's), the other
two a port where nobody is; whether they find Aeri is checked by run.ps1 on the build server."""
import ctypes, os, subprocess, sys, time
from ctypes import wintypes as wt
root = os.path.abspath(sys.argv[1]); data = os.path.join(root, "Aeri", "data")
u, k = ctypes.WinDLL("user32"), ctypes.WinDLL("kernel32"); u.CreateDesktopW.restype = wt.HANDLE
desk = u.CreateDesktopW("PackageTest", None, None, 0, 0x10000000, None)
class Startup(ctypes.Structure): _fields_ = [("cb", wt.DWORD), ("r", wt.LPWSTR), ("desktop", wt.LPWSTR), ("rest", ctypes.c_byte * 88)]
class Process(ctypes.Structure): _fields_ = [("process", wt.HANDLE), ("thread", wt.HANDLE), ("pid", wt.DWORD), ("tid", wt.DWORD)]
os.environ.update(YTM_DATA_DIR=data, AERI_PORT="26588")
s, p = Startup(cb=ctypes.sizeof(Startup), desktop="PackageTest"), Process()
line = ctypes.create_unicode_buffer(f'cmd.exe /c ""{root}\\Start all.cmd""')
assert k.CreateProcessW(None, line, None, None, False, 0x08000000, None, None, ctypes.byref(s), ctypes.byref(p))
time.sleep(1); ron = os.path.join(data, "app.ron"); first = open(ron).read(); print("written by the script:", first.strip())
time.sleep(40)
ps = subprocess.run(["powershell", "-NoProfile", "-Command", f"Get-CimInstance Win32_Process | Where-Object {{ $_.ExecutablePath -like '{root}\\*' }} | ForEach-Object {{ \"$($_.ProcessId) $($_.Name) $([int]($_.WorkingSetSize/1MB)) MB\" }}"], capture_output=True, text=True).stdout.split("\n")
ours = [l for l in ps if l.strip()]; print("running:", ours)
now = open(ron, encoding="utf8").read(); print("saved by Aeri since:", now != first, "| still on:", '"remote_enabled": "1"' in now or '"remote_enabled":"1"' in now, "|", len(now), "bytes")
for l in ours: subprocess.run(["taskkill", "/F", "/PID", l.split()[0]], capture_output=True)
print("all well" if len(ours) >= 3 and first != "" and "remote_enabled" in now else "WRONG")
