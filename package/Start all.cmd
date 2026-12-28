@echo off
rem Starts Aeri, the wallpaper and the lamps. One that already runs is left as it is.
cd /d "%~dp0"
rem Only the first time: Aeri tells the other two what's playing over its "Stream Deck" switch.
if not exist "Aeri\data\app.ron" (
  if not exist "Aeri\data" mkdir "Aeri\data"
  > "Aeri\data\app.ron" echo {"remote_enabled": "1"}
)
if not exist "Aeri\portable.txt" type nul > "Aeri\portable.txt"
start "" /d "%~dp0Aeri" "%~dp0Aeri\aeri-automix.exe"
start "" /d "%~dp0Wallpaper" "%~dp0Wallpaper\aeri-wallpaper.exe"
start "" /d "%~dp0Ambience" "%~dp0Ambience\aeri-room-ambience.exe"
