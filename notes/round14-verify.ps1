$ErrorActionPreference = 'Stop'
$build = Join-Path $PSScriptRoot ('build-' + [Guid]::NewGuid().ToString('N'))
[void][IO.Directory]::CreateDirectory($build)
$oldPath = $env:LEAN_PATH
Push-Location $PSScriptRoot
try {
    $env:LEAN_PATH = $build
    & lean '+leanprover/lean4:v4.33.1' --version
    if ($LASTEXITCODE -ne 0) {throw 'Lean 4.33.1 unavailable'}
    foreach ($name in @('round14Factors','round14Sauer','round14Automaton')) {
        $target = Join-Path $build ($name + '.olean')
        & lean '+leanprover/lean4:v4.33.1' -o $target ($name + '.lean')
        if ($LASTEXITCODE -ne 0) {throw "Failed: $name"}
        Write-Output "Checked $name"
    }
} finally {
    $env:LEAN_PATH = $oldPath
    Pop-Location
}
