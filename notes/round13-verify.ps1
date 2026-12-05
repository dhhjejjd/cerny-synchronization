$ErrorActionPreference = 'Stop'
$build = Join-Path $PSScriptRoot ('build-' + [Guid]::NewGuid().ToString('N'))
[void][IO.Directory]::CreateDirectory($build)
$oldPath = $env:LEAN_PATH
Push-Location $PSScriptRoot
try {
    $env:LEAN_PATH = $build
    & lean '+leanprover/lean4:v4.33.1' --version
    if ($LASTEXITCODE -ne 0) { throw 'Lean toolchain unavailable' }
    foreach ($module in @('round12EdgeBudget','round13Splits','round13Prepend','round13Shore','round13Columns','round13Packing')) {
        $target = Join-Path $build ($module + '.olean')
        & lean '+leanprover/lean4:v4.33.1' -o $target ($module + '.lean')
        if ($LASTEXITCODE -ne 0) { throw "Compilation failed for $module" }
        Write-Output "Checked $module"
    }
}
finally {
    $env:LEAN_PATH = $oldPath
    Pop-Location
}
