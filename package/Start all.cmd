@echo off
rem Starts Aeri, the wallpaper and the lamps. One that already runs is left as it is.
cd /d "%~dp0"
rem Only the first time, never over settings that are there: the look from the pictures, Automix, and
rem the "Stream Deck" switch, over which Aeri tells the other two what's playing.
if not exist "Aeri\data\app.ron" (
  if not exist "Aeri\data" mkdir "Aeri\data"
  copy "Aeri\look.ron" "Aeri\data\app.ron" >nul
)
if not exist "Aeri\portable.txt" type nul > "Aeri\portable.txt"
start "" /d "%~dp0Aeri" "%~dp0Aeri\aeri-automix.exe"
start "" /d "%~dp0Wallpaper" "%~dp0Wallpaper\aeri-wallpaper.exe"
start "" /d "%~dp0Ambience" "%~dp0Ambience\aeri-room-ambience.exe"
