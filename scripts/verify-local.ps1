$ErrorActionPreference = "Stop"
$env:PYTHONDONTWRITEBYTECODE = "1"
function Assert-LastExitCode {
  param([string]$StepName)
  if ($LASTEXITCODE -ne 0) {
    throw "$StepName failed with exit code $LASTEXITCODE"
  }
}

Write-Host "== Python unit tests =="
python -m pytest `
  labs\lab1301_sast_bandit\tests `
  labs\lab1501_etl\tests `
  labs\lab1601_gigachat\tests `
  labs\lab1701_cloud_deploy\fullstack-app\backend\tests `
  -p no:cacheprovider `
  -q
Assert-LastExitCode "Python unit tests"

Write-Host "== Bandit fixed Flask app =="
python -m bandit -c labs\lab1301_sast_bandit\.bandit labs\lab1301_sast_bandit\src\app.py -f txt
Assert-LastExitCode "Bandit"

Write-Host "== Node syntax check =="
node --check labs\lab1302_owasp_sca\src\app.js
Assert-LastExitCode "Node check app.js"
node --check labs\lab1302_owasp_sca\src\public\main.js
Assert-LastExitCode "Node check main.js"

Write-Host "== JSON validation =="
python -m json.tool labs\lab1602_airtable\airtable_schema.json | Out-Null
Assert-LastExitCode "Airtable schema JSON"
python -m json.tool labs\lab1602_airtable\integration\webhook_config.json | Out-Null
Assert-LastExitCode "Webhook JSON"
python -m json.tool labs\lab1601_gigachat\report\analysis.json | Out-Null
Assert-LastExitCode "GigaChat analysis JSON"

Write-Host "== ETL artifacts =="
if (-not (Test-Path labs\lab1501_etl\sales.db)) {
  throw "Missing labs\lab1501_etl\sales.db. Run: python labs\lab1501_etl\src\etl_pipeline.py"
}

$graphs = @(
  "labs\lab1501_etl\report\graphs\category_revenue.png",
  "labs\lab1501_etl\report\graphs\monthly_revenue.png",
  "labs\lab1501_etl\report\graphs\category_share.png"
)

foreach ($graph in $graphs) {
  if (-not (Test-Path $graph)) {
    throw "Missing graph: $graph"
  }
}

Write-Host "== Dockerfiles =="
$dockerfiles = Get-ChildItem -Path labs -Recurse -File -Filter Dockerfile
if ($dockerfiles.Count -lt 10) {
  throw "Expected at least 10 lab Dockerfiles, found $($dockerfiles.Count)"
}

Write-Host "All local checks passed."
