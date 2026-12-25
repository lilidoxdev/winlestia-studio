# Prépare le bureau de démonstration puis lance un scénario Python : scene.ps1 <scenario.py>
param([string]$Scenario='essai.py')
$ErrorActionPreference='Continue'
$out="$PWD\out"; New-Item -ItemType Directory -Force $out | Out-Null
"$((Get-CimInstance Win32_OperatingSystem).Caption) $([Environment]::OSVersion.Version) coeurs=$env:NUMBER_OF_PROCESSORS"
(Get-CimInstance Win32_VideoController).Name
try { Set-DisplayResolution -Width 1920 -Height 1080 -Force } catch { "resolution: $_" }
Add-Type @'
using System;using System.Text;using System.Runtime.InteropServices;
public static class W{ delegate bool P(IntPtr h,IntPtr l);
[DllImport("user32")] static extern bool EnumWindows(P p,IntPtr l);[DllImport("user32")] static extern bool IsWindowVisible(IntPtr h);
[DllImport("user32")] static extern bool ShowWindow(IntPtr h,int c);[DllImport("user32",CharSet=CharSet.Unicode)] static extern int GetClassName(IntPtr h,StringBuilder s,int n);
public static string HideConsoles(){var r="";EnumWindows((h,l)=>{var s=new StringBuilder(99);GetClassName(h,s,99);var c=s.ToString();
if(IsWindowVisible(h)&&(c=="ConsoleWindowClass"||c.StartsWith("CASCADIA"))){ShowWindow(h,0);r+=c+" ";}return true;},IntPtr.Zero);return r;}}
'@
"consoles masquees: $([W]::HideConsoles())"
Remove-Item "$env:PUBLIC\Desktop\*","$env:USERPROFILE\Desktop\*" -Recurse -Force -EA SilentlyContinue
$k='HKCU:\Software\Microsoft\Windows\CurrentVersion\Explorer\HideDesktopIcons\NewStartPanel'; New-Item $k -Force | Out-Null
Set-ItemProperty $k '{645FF040-5081-101B-9F08-00AA002F954E}' 1 -Type DWord
Copy-Item assets 'C:\Demo' -Recurse -Force
$p=Start-Process "$env:RUNNER_TEMP\WinlestiaSetup.exe" -ArgumentList '/S' -PassThru; if(-not $p.WaitForExit(600000)){"setup trop long"}; "setup code $($p.ExitCode)"
$root="$env:LOCALAPPDATA\Programs\Winlestia"; $exe="$root\Glass-v5\Winlestia.exe"
$data="$env:LOCALAPPDATA\Panneaux"; New-Item -ItemType Directory -Force "$data\Caelestia","$data\winjets" | Out-Null
"prefs apres setup:"; Get-Content "$data\preferences-glass.json" -EA SilentlyContinue | Select-Object -First 40
function Json($o,$f){ [IO.File]::WriteAllText($f,($o|ConvertTo-Json -Depth 8)) }
$pf="$data\preferences-glass.json"; $o=if(Test-Path $pf){Get-Content $pf -Raw|ConvertFrom-Json -AsHashtable}else{@{}}
foreach($e in @{AutoTheme=$true;TourDone=$true;DockAutoHide=$false;DockFloating=$true;SocialRailVisible=$false;PeripheralBatteryEnabled=$false}.GetEnumerator()){$o[$e.Key]=$e.Value}
Json $o $pf
Json @{seenStamp='studio';done=$true} "$data\Caelestia\tutorial.json"
Json @{city='Lisbon'} "$data\Caelestia\weather.json"
$pr="$data\profil.json"; $q=if(Test-Path $pr){Get-Content $pr -Raw|ConvertFrom-Json -AsHashtable}else{@{}}; $q['displayName']='Alex'; Json $q $pr
$n=0; $inst=foreach($i in @(@('horloge',1192,60,352,168),@('meteo',1544,60,352,168),@('calendrier',1544,244,352,352),@('systeme',1192,244,336,352),@('stockage',1544,860,352,168))){$n++
 @{id="demo$n";packageId="winlestia.$($i[0])";hidden=$false;geometry=@{screen='';x=$i[1];y=$i[2];w=$i[3];h=$i[4];nx=0;ny=0;recovered=$false};settings=@{};state=@{}}}
Json @{version=1;instances=@($inst)} "$data\winjets\instances.json"
$env:WL_ROOT=$root; $env:WL_OUT=$out
if(-not(Get-Command ffmpeg -EA SilentlyContinue)){ choco install ffmpeg -y --no-progress | Select-Object -Last 1; $env:Path="C:\ProgramData\chocolatey\bin;$env:Path" }
ffmpeg -version | Select-Object -First 1
Start-Process $exe -ArgumentList '--qt-shell --show' -WorkingDirectory (Split-Path $exe)
Start-Sleep 40
"consoles masquees: $([W]::HideConsoles())"
python -m pip install -q pillow
python $Scenario
New-Item -ItemType Directory -Force "$out\logs" | Out-Null
Copy-Item "$data\glass.log","$data\Caelestia\frontend.log","$data\winjets\instances.json",$pf "$out\logs" -EA SilentlyContinue
exit 0
