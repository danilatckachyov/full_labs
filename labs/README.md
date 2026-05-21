# Карта лабораторных работ

| Папка | Содержание |
|------|------------|
| `lab1301_sast_bandit` | Flask-приложение, уязвимый и исправленный код, Bandit-отчеты, тесты |
| `lab1302_owasp_sca` | Express-приложение с защитой от XSS/SQLi/SSRF, security workflow |
| `lab1401_postgresql` | SQL-схема интернет-магазина, аналитические запросы, индексы |
| `lab1402_mongodb` | MongoDB init, CRUD, aggregation, comparison, indexes |
| `lab1501_etl` | Python ETL, CSV, SQLite, графики, тесты |
| `lab1502_kafka` | Docker Compose Kafka, producer, consumer, windowed consumer |
| `lab1601_gigachat` | GigaChat client, generated code, refactoring, tests, analysis |
| `lab1602_airtable` | Airtable schema, exported CSV, webhook config, report answers |
| `lab1701_cloud_deploy` | Fullstack app: Next.js frontend, FastAPI backend, Docker, cloud commands |
| `lab1702_cicd` | GitHub Actions, Terraform, deploy scripts, CI/CD documentation |

## Docker

В каждой папке лабораторной есть свой `Dockerfile`. Общая сборка:

```powershell
powershell -ExecutionPolicy Bypass -File scripts\build-images.ps1
```

Все теги и примеры запуска перечислены в [../DOCKER.md](D:/Fork/fordanila/DOCKER.md).

## Проверено локально

- Python syntax: `python -m compileall labs`
- Unit tests: `15 passed`
- Node syntax: `node --check` для Express-файлов
- Bandit: исправленный `lab1301_sast_bandit/src/app.py` без находок
- ETL: создан `lab1501_etl/sales.db` и PNG-графики в `lab1501_etl/report/graphs`

## Не выполнялось локально

Реальный деплой Vercel/Yandex Cloud, запуск Airtable, GigaChat API, Kafka Docker cluster, PostgreSQL и MongoDB требуют личных аккаунтов, токенов или локальных сервисов. Для этих частей подготовлены все конфиги, скрипты и места под скриншоты.
