$ErrorActionPreference = "Stop"

$dockerfiles = Get-ChildItem -Path labs -Recurse -File -Filter Dockerfile | Sort-Object FullName
if (-not $dockerfiles) {
  throw "No Dockerfiles found"
}

foreach ($dockerfile in $dockerfiles) {
  Write-Host $dockerfile.FullName
}

Write-Host "Found $($dockerfiles.Count) Dockerfiles."

