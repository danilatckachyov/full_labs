group "default" {
  targets = [
    "lab1301",
    "lab1302",
    "lab1401",
    "lab1402",
    "lab1501",
    "lab1502",
    "lab1601",
    "lab1602",
    "lab1701",
    "lab1702"
  ]
}

target "lab1301" {
  context = "labs/lab1301_sast_bandit"
  tags = ["fordanila-lab1301-sast-bandit:latest"]
}

target "lab1302" {
  context = "labs/lab1302_owasp_sca"
  tags = ["fordanila-lab1302-owasp-sca:latest"]
}

target "lab1401" {
  context = "labs/lab1401_postgresql"
  tags = ["fordanila-lab1401-postgresql:latest"]
}

target "lab1402" {
  context = "labs/lab1402_mongodb"
  tags = ["fordanila-lab1402-mongodb:latest"]
}

target "lab1501" {
  context = "labs/lab1501_etl"
  tags = ["fordanila-lab1501-etl:latest"]
}

target "lab1502" {
  context = "labs/lab1502_kafka"
  tags = ["fordanila-lab1502-kafka-app:latest"]
}

target "lab1601" {
  context = "labs/lab1601_gigachat"
  tags = ["fordanila-lab1601-gigachat:latest"]
}

target "lab1602" {
  context = "labs/lab1602_airtable"
  tags = ["fordanila-lab1602-airtable:latest"]
}

target "lab1701" {
  context = "labs/lab1701_cloud_deploy"
  tags = ["fordanila-lab1701-cloud-deploy:latest"]
}

target "lab1702" {
  context = "labs/lab1702_cicd"
  tags = ["fordanila-lab1702-cicd:latest"]
}

