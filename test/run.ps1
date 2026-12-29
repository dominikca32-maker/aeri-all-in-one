# Unpacks the ZIP, starts everything as a user would and checks that the three find each other.
# For the build server: it starts Aeri for real.  run.ps1 <zip> [folder with OpenGL files, if there is no graphics card]
$ErrorActionPreference = 'Stop'
$dir = Join-Path $env:RUNNER_TEMP 'aio test'; Expand-Archive $args[0] $dir
$root = (Get-ChildItem $dir -Directory)[0].FullName
if ($args[1]) { Copy-Item "$($args[1])\*.dll" "$root\Aeri"; $env:GALLIUM_DRIVER = "llvmpipe" }
& cmd /c "`"$root\Start all.cmd`""
Start-Sleep 45
$bad = 0
foreach ($p in 'aeri-automix', 'aeri-wallpaper', 'aeri-room-ambience') { $on = [bool](Get-Process $p -ErrorAction SilentlyContinue); "$p runs: $on"; if (-not $on) { $bad++ } }
New-Item -ItemType Directory -Force seen | Out-Null
Add-Type -AssemblyName System.Windows.Forms, System.Drawing
$b = [Windows.Forms.SystemInformation]::VirtualScreen; $i = New-Object Drawing.Bitmap $b.Width, $b.Height
[Drawing.Graphics]::FromImage($i).CopyFromScreen($b.Location, [Drawing.Point]::Empty, $b.Size); $i.Save("$PWD\seen\screen.png")
$c = New-Object Net.Sockets.TcpClient; try { $c.Connect('127.0.0.1', 26540); 'Aeri answers the other two: True' } catch { 'Aeri answers the other two: False'; $bad++ }
foreach ($p in 'aeri-wallpaper', 'aeri-room-ambience') {
    $id = (Get-Process $p -ErrorAction SilentlyContinue).Id
    $on = [bool]($id -and (Get-NetTCPConnection -RemotePort 26540 -State Established -ErrorAction SilentlyContinue | Where-Object OwningProcess -in $id)); "$p is connected to Aeri: $on"; if (-not $on) { $bad++ } }
Get-Content "$root\*\*.log", "$root\Aeri\data\*.log" -ErrorAction SilentlyContinue
Get-WinEvent -FilterHashtable @{ LogName = 'Application'; Id = 1000, 1001; StartTime = (Get-Date).AddMinutes(-3) } -ErrorAction SilentlyContinue | Where-Object Message -match 'aeri' | Select-Object -First 2 | ForEach-Object Message
$before = Get-Content -Raw "$root\Aeri\data\app.ron"; "app.ron: $($before.Length) characters"
foreach ($k in 'visualizer', 'reactive_bg', 'automix') { if ($before -notmatch """$k""\s*:\s*""1""") { "$k is not on"; $bad++ } }
if ($before -notmatch 'remote_enabled"?\s*:\s*"1"') { $bad++ }
& "$root\Wallpaper\aeri-wallpaper.exe" --exit; & "$root\Ambience\aeri-room-ambience.exe" --exit
Get-Process aeri-automix -ErrorAction SilentlyContinue | Stop-Process -Force
# As a second start with own settings: they stay.
Start-Sleep 2; [IO.File]::WriteAllText("$root\Aeri\data\app.ron", '{"remote_enabled": "0"}')
& cmd /c "`"$root\Start all.cmd`""; Start-Sleep 2
$kept = (Get-Content -Raw "$root\Aeri\data\app.ron") -match '"remote_enabled": "0"'; "own settings stay: $kept"; if (-not $kept) { $bad++ }
Get-Process aeri-automix, aeri-wallpaper, aeri-room-ambience -ErrorAction SilentlyContinue | Stop-Process -Force
exit $bad
