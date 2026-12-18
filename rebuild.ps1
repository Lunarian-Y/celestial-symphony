# Run from PowerShell inside the scene. Rebuild into a new folder, leave edits intact.
param([string]$Name = ('build-'+(Get-Date -Format yyyyMMddHHmmss)),[switch]$Remodel)
$ErrorActionPreference='Stop'
Set-Location $PSScriptRoot
if ($Name -notmatch '^[A-Za-z][A-Za-z0-9_-]+$' -or (Test-Path $Name)) {throw 'Use a new name.'}
$s=(Resolve-Path '../../.agents/skills/live-scene-ue5/scripts').Path
$env:TEMP=$env:TMP=(Resolve-Path tmp).Path
$env:PYTHONUTF8=1
$env:PYTHONDONTWRITEBYTECODE=1
$proj=(Resolve-Path Source/Unreal/Astral.uproject).Path
$env:PASS='Symphony'
$env:FINISH='Concert'
$env:VARIANT='B'
function Invoke-AstralStep {
 param([scriptblock] $Step)
 & $Step
 if ($LASTEXITCODE -ne 0) {throw "Failed: $Step"}
}
if ($Remodel) {
 $out=New-Item -Type Directory -Path $Name
 Copy-Item -Path '*.py' -Destination $out
 New-Item -Type Directory -Path "$Name/Art"|Out-Null
 $env:PART=''
 $b=(Get-Content env.json -Raw|ConvertFrom-Json).blender[0].path
 Invoke-AstralStep {& $b --factory-startup -b --python-exit-code 1 -P "$Name/model.py"}
 Write-Host "New Blender & FBX assets in $Name/Art. Running level untouched."
 return
}
Invoke-AstralStep {python "$s/ue5_runner.py" --gpu --uproject $proj --script read.py --log-out "tmp/$Name-read.log"}
$state=Get-Content Review/readback.json -Raw |ConvertFrom-Json
if($state.active[0] -notlike '*AstralModeFinal*'){throw 'Unexpected default mode. Inspect the saved map.'}
Invoke-AstralStep {python "$s/package_windows.py" --uproject $proj --out-dir $Name --config Shipping --log-out "tmp/$Name-pack.log"}
