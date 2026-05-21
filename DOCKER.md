# Docker images

Каждая лабораторная имеет отдельный Docker image. Образы можно собрать все сразу:

```powershell
powershell -ExecutionPolicy Bypass -File scripts\build-images.ps1
```

Или через Docker Buildx Bake:

```bash
docker buildx bake
```

Перед сборкой должен быть запущен Docker Desktop или другой Docker daemon:

```bash
docker info
```

## Images

| Лаба | Image tag | Назначение |
|---|---|---|
| 13.1 | `fordanila-lab1301-sast-bandit:latest` | Flask app / tests / Bandit |
| 13.2 | `fordanila-lab1302-owasp-sca:latest` | Express app |
| 14.1 | `fordanila-lab1401-postgresql:latest` | PostgreSQL с init schema |
| 14.2 | `fordanila-lab1402-mongodb:latest` | MongoDB с init scripts |
| 15.1 | `fordanila-lab1501-etl:latest` | ETL pipeline / tests |
| 15.2 | `fordanila-lab1502-kafka-app:latest` | Kafka producer/consumer app |
| 16.1 | `fordanila-lab1601-gigachat:latest` | GigaChat client / tests |
| 16.2 | `fordanila-lab1602-airtable:latest` | Airtable schema validation/export helper |
| 17.1 | `fordanila-lab1701-cloud-deploy:latest` | FastAPI backend image for cloud deploy |
| 17.2 | `fordanila-lab1702-cicd:latest` | CI/CD/Terraform helper image |

## Примеры запуска после сборки

```bash
docker run --rm -p 5000:5000 -e API_KEY=REPLACE_WITH_API_KEY -e LAB_MODE=app fordanila-lab1301-sast-bandit:latest
docker run --rm -p 3000:3000 fordanila-lab1302-owasp-sca:latest
docker run --rm -p 5432:5432 -e POSTGRES_PASSWORD=REPLACE_WITH_POSTGRES_PASSWORD fordanila-lab1401-postgresql:latest
docker run --rm -p 27017:27017 fordanila-lab1402-mongodb:latest
docker run --rm -e LAB_MODE=run fordanila-lab1501-etl:latest
docker run --rm -e KAFKA_ROLE=producer -e KAFKA_BOOTSTRAP_SERVERS=host.docker.internal:9092 fordanila-lab1502-kafka-app:latest
docker run --rm -e GIGACHAT_CREDENTIALS=REPLACE_WITH_GIGACHAT_CREDENTIALS -e LAB_MODE=connection fordanila-lab1601-gigachat:latest
docker run --rm -e AIRTABLE_API_KEY=REPLACE_WITH_AIRTABLE_API_KEY -e AIRTABLE_BASE_ID=REPLACE_WITH_AIRTABLE_BASE_ID -e LAB_MODE=export fordanila-lab1602-airtable:latest
docker run --rm -p 8000:8000 -e DATABASE_URL=sqlite:///./bookdb.sqlite3 fordanila-lab1701-cloud-deploy:latest
docker run --rm fordanila-lab1702-cicd:latest
```

`.env.example` есть в каждой лабораторной или внутри её runtime-проекта.

## Статус проверки

`docker buildx bake --print` успешно читает все 10 target'ов. Реальная сборка требует запущенного Docker daemon.
