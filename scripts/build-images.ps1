$ErrorActionPreference = "Stop"

docker info | Out-Null
if ($LASTEXITCODE -ne 0) {
  throw "Docker daemon is not available. Start Docker Desktop and run this script again."
}

$images = @(
  @{ Context = "labs\lab1301_sast_bandit"; Tag = "fordanila-lab1301-sast-bandit:latest" },
  @{ Context = "labs\lab1302_owasp_sca"; Tag = "fordanila-lab1302-owasp-sca:latest" },
  @{ Context = "labs\lab1401_postgresql"; Tag = "fordanila-lab1401-postgresql:latest" },
  @{ Context = "labs\lab1402_mongodb"; Tag = "fordanila-lab1402-mongodb:latest" },
  @{ Context = "labs\lab1501_etl"; Tag = "fordanila-lab1501-etl:latest" },
  @{ Context = "labs\lab1502_kafka"; Tag = "fordanila-lab1502-kafka-app:latest" },
  @{ Context = "labs\lab1601_gigachat"; Tag = "fordanila-lab1601-gigachat:latest" },
  @{ Context = "labs\lab1602_airtable"; Tag = "fordanila-lab1602-airtable:latest" },
  @{ Context = "labs\lab1701_cloud_deploy"; Tag = "fordanila-lab1701-cloud-deploy:latest" },
  @{ Context = "labs\lab1702_cicd"; Tag = "fordanila-lab1702-cicd:latest" }
)

foreach ($image in $images) {
  Write-Host "== Building $($image.Tag) =="
  docker build -t $image.Tag $image.Context
  if ($LASTEXITCODE -ne 0) {
    throw "Docker build failed for $($image.Tag)"
  }
}

Write-Host "All lab images built successfully."
