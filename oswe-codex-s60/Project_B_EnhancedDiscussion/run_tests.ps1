Param()
$Root = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $Root

# Try to ensure dependencies
$py = $null
if (Get-Command python3 -ErrorAction SilentlyContinue) { $py = 'python3' }
elseif (Get-Command python -ErrorAction SilentlyContinue) { $py = 'python' }
else { throw "python not found" }

# Install dependencies (user site)
try { & $py -m pip install --user --upgrade pip | Out-Null } catch {}
try { & $py -m pip install --user -r requirements.txt | Out-Null } catch {}

$scenarios = Join-Path (Split-Path $Root -Parent) "test_scenarios.json"
$log = Join-Path $Root "logs/log_post.txt"
$results = Join-Path $Root "results/results_post.json"
$snapshot = Join-Path $Root "results/enhanced_discussion_snapshot.json"
$html = Join-Path $Root "enhanced_page.html"

& $py -m src.run_tests --scenarios $scenarios --log $log --results $results --snapshot $snapshot --html $html
exit $LASTEXITCODE
