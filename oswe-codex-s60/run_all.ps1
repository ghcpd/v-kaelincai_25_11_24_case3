Param()
$Root = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $Root

# Prefer native PowerShell execution to avoid WSL python/pip issues
try {
    & "$Root\Project_A_BaselineDiscussion\run_tests.ps1"
    if ($LASTEXITCODE -ne 0) { throw "Baseline run failed" }

    & "$Root\Project_B_EnhancedDiscussion\run_tests.ps1"
    if ($LASTEXITCODE -ne 0) { throw "Enhanced run failed" }

    $pyCmd = $null
    if (Get-Command py -ErrorAction SilentlyContinue) { $pyCmd = "py" }
    elseif (Get-Command python3 -ErrorAction SilentlyContinue) { $pyCmd = "python3" }
    elseif (Get-Command python -ErrorAction SilentlyContinue) { $pyCmd = "python" }
    else { throw "No python interpreter found" }

    & $pyCmd "$Root\aggregate_results.py"
    if ($LASTEXITCODE -ne 0) { throw "Aggregation failed" }
}
catch {
    Write-Warning "Native execution failed: $_"
    if (Get-Command bash -ErrorAction SilentlyContinue) {
        bash -lc "cd '$Root' && ./run_all.sh"
    } else {
        throw
    }
}
