param(
    [Parameter(Mandatory=$true)][string]$Blender
)
$ErrorActionPreference = 'Stop'
Set-Location (Join-Path $PSScriptRoot '..')
if (-not (Test-Path -LiteralPath $Blender -PathType Leaf)) { throw 'Blender executable not found' }
function Invoke-Blender {
    & $Blender @args
    if ($LASTEXITCODE -ne 0) { throw "Blender failed: $LASTEXITCODE" }
}
Invoke-Blender --version
Invoke-Blender --background --python-exit-code 1 --python scripts/blender_smoke.py
$dir = Join-Path 'artifacts' ([guid]::NewGuid().ToString('N'))
New-Item -ItemType Directory -Path $dir | Out-Null
$variants = @(
    @{ Name='neutral'; Volume='0.5'; Muscle='0.5' },
    @{ Name='lean'; Volume='0.2'; Muscle='0.3' },
    @{ Name='muscular'; Volume='0.5'; Muscle='0.85' },
    @{ Name='robust'; Volume='0.8'; Muscle='0.4' }
)
foreach ($v in $variants) {
    $blend = Join-Path $dir ($v.Name + '.blend')
    $glb = Join-Path $dir ($v.Name + '.glb')
    Invoke-Blender --background --python-exit-code 1 --python scripts/generate_human.py -- --output $blend --volume $v.Volume --muscle $v.Muscle
    Invoke-Blender --background $blend --python-exit-code 1 --python scripts/export_human_glb.py -- --output $glb
    Invoke-Blender --background --factory-startup --python-exit-code 1 --python scripts/render_preview.py -- --input $glb --output (Join-Path $dir 'previews')
}
Write-Host "Local artifacts: $dir"
