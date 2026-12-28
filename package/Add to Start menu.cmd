@echo off
rem Adds "Aeri All in One" to your own Start menu. Delete the entry there to undo it.
set "AERI_AIO=%~dp0"
powershell -NoProfile -Command "$d=$env:AERI_AIO.TrimEnd('\'); $s=(New-Object -ComObject WScript.Shell).CreateShortcut((Join-Path ([Environment]::GetFolderPath('Programs')) 'Aeri All in One.lnk')); $s.TargetPath=(Join-Path $d 'Start all.cmd'); $s.WorkingDirectory=$d; $s.WindowStyle=7; $s.IconLocation=(Join-Path $d 'Aeri\aeri-automix.exe')+',0'; $s.Save()" && echo Done: look for "Aeri All in One" in the Start menu.
pause
