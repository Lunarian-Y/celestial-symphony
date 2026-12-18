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
 Copy-Item -Path model.py,layout.py,detail.py,palace.py,coda.py,filigree.py,palette.py -Destination $out
 New-Item -Type Directory -Path "$Name/Art"|Out-Null
 $env:PART=''
 $b=(Get-Content env.json -Raw|ConvertFrom-Json).blender[0].path
 Invoke-AstralStep {& $b --factory-startup -b --python-exit-code 1 -P "$Name/model.py"}
 $assets=Get-Content "$Name/Art/Symphony.json" -Raw | ConvertFrom-Json
 if (!$assets -or !(Test-Path -LiteralPath "$Name/Art/Symphony.blend")) {throw 'Missing Blender result.'}
 foreach ($asset in $assets) {
  $fbx=Get-Item -LiteralPath "$Name/Art/$($asset.name).fbx"
  if (!$fbx.Length -or $asset.tri -le 0) {throw "Incomplete mesh $($asset.name)"}
 }
 Write-Host "New Blender & FBX assets in $Name/Art. Running level untouched."
 return
}
$readout="tmp/$Name-$([guid]::NewGuid().ToString('N')).json"
$oldReadout=$env:ASTRAL_READOUT
try {
 $env:ASTRAL_READOUT=$readout
 Invoke-AstralStep {python "$s/ue5_runner.py" --gpu --uproject $proj --script read.py --log-out "tmp/$Name-read.log"}
} finally {
 $env:ASTRAL_READOUT=$oldReadout
}
$state=Get-Content -LiteralPath $readout -Raw |ConvertFrom-Json
$manifest=Get-Content ASSET_MANIFEST.json -Raw |ConvertFrom-Json
if (!$state.player -or ($state.active -join '|') -cne ($manifest.gameplay -join '|')) {throw "Check PlayerStart and gameplay classes in $readout"}
foreach ($asset in $manifest.assets) {
 $key=$asset.name
 if ($state.paths.$key -cne "$($asset.ue).$key" -or $state.$key[2] -ne 'NoCollision' -or !$state.$key[3]) {
  throw "Check mesh, collision and materials for $key in $readout"
 }
}
Write-Host "Verified saved level in $readout"
Invoke-AstralStep {python "$s/package_windows.py" --uproject $proj --out-dir $Name --config Shipping --log-out "tmp/$Name-pack.log"}
