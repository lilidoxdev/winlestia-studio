$ErrorActionPreference='Continue'
$out="$PWD\out"; New-Item -ItemType Directory -Force $out | Out-Null
"$((Get-CimInstance Win32_OperatingSystem).Caption) $([Environment]::OSVersion.Version) coeurs=$env:NUMBER_OF_PROCESSORS"
Get-CimInstance Win32_VideoController | Format-List Name,CurrentHorizontalResolution,CurrentVerticalResolution
"session interactive: $([Environment]::UserInteractive) $((Get-Process -Id $PID).SessionId)"
try { Set-DisplayResolution -Width 1920 -Height 1080 -Force } catch { "resolution: $_" }
Add-Type -AssemblyName System.Windows.Forms,System.Drawing
function Shot($n){ $b=[Windows.Forms.SystemInformation]::VirtualScreen; $i=New-Object Drawing.Bitmap $b.Width,$b.Height; $g=[Drawing.Graphics]::FromImage($i); $g.CopyFromScreen(0,0,0,0,$i.Size); $i.Save("$out\$n.png"); $g.Dispose();$i.Dispose(); "$n $($b.Width)x$($b.Height)" }
Shot '00-avant'
$p=Start-Process "$env:RUNNER_TEMP\WinlestiaSetup.exe" -ArgumentList '/S' -PassThru; if(-not $p.WaitForExit(600000)){"setup trop long"}; "setup code $($p.ExitCode)"
$root="$env:LOCALAPPDATA\Programs\Winlestia"; $exe="$root\Glass-v5\Winlestia.exe"; $cli="$root\Glass-v5\cli\winlestia.exe"
"version $((Get-Item $exe).VersionInfo.ProductVersion) compagnons=$(Test-Path "$root\Caelestia-Windows\compagnons")"
Copy-Item assets 'C:\Demo' -Recurse -Force
Start-Process $exe -ArgumentList '--qt-shell --show' -WorkingDirectory (Split-Path $exe)
Start-Sleep 40; Shot '01-lance'
& $cli status
& $cli wallpaper 'C:\Demo\teal-dunes.png' --display 1; Start-Sleep 8; Shot '02-teal'
& $cli panel dashboard; Start-Sleep 5; Shot '03-dashboard'
& $cli panel dashboard; Start-Sleep 2; & $cli panel palette; Start-Sleep 5; Shot '04-palette'
[Windows.Forms.SendKeys]::SendWait('{ESC}'); Start-Sleep 2
Start-Process "$root\Glass-v5\Winlestia.Files.exe" -ArgumentList '"C:\Demo\Lantern Cafe"'; Start-Sleep 10; Shot '05-files'
where.exe ffmpeg; if($LASTEXITCODE){ choco install ffmpeg -y --no-progress | Select-Object -Last 2 }
$env:Path="C:\ProgramData\chocolatey\bin;$env:Path"
ffmpeg -hide_banner -y -f gdigrab -framerate 60 -i desktop -t 8 -c:v libx264 -preset ultrafast -crf 14 "$out\test60.mp4" 2>&1 | Select-Object -Last 4
Copy-Item "$env:LOCALAPPDATA\Panneaux\glass.log" $out -EA SilentlyContinue
Get-Process | Where-Object {$_.ProcessName -match 'Winlestia|pythonw'} | Format-Table ProcessName,CPU,WorkingSet64
exit 0
