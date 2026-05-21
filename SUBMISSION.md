# Итоговая сдача лабораторных 13-17

Все работы разложены в каталоге [labs](D:/Fork/fordanila/labs).

## Быстрая карта

| Лабораторная | Папка | Готовые артефакты |
|---|---|---|
| 13.1 SAST Bandit | [lab1301_sast_bandit](D:/Fork/fordanila/labs/lab1301_sast_bandit) | Flask app, vulnerable/fixed code, Bandit reports, tests, answers |
| 13.2 OWASP/SCA | [lab1302_owasp_sca](D:/Fork/fordanila/labs/lab1302_owasp_sca) | Express app, XSS/SQLi/SSRF fixes, security workflow, answers |
| 14.1 PostgreSQL | [lab1401_postgresql](D:/Fork/fordanila/labs/lab1401_postgresql) | schema.sql, queries.sql, index_analysis.sql, answers |
| 14.2 MongoDB | [lab1402_mongodb](D:/Fork/fordanila/labs/lab1402_mongodb) | init.js, CRUD/aggregation scripts, indexes, answers |
| 15.1 ETL | [lab1501_etl](D:/Fork/fordanila/labs/lab1501_etl) | CSV, ETL pipeline, SQLite DB, graphs, tests, answers |
| 15.2 Kafka | [lab1502_kafka](D:/Fork/fordanila/labs/lab1502_kafka) | docker-compose, producer, consumer, windowed consumer, answers |
| 16.1 GigaChat | [lab1601_gigachat](D:/Fork/fordanila/labs/lab1601_gigachat) | API client, generated/refactored code, tests, analysis, answers |
| 16.2 Airtable | [lab1602_airtable](D:/Fork/fordanila/labs/lab1602_airtable) | schema JSON, CSV exports, webhook config, comparison, answers |
| 17.1 Cloud Deploy | [lab1701_cloud_deploy](D:/Fork/fordanila/labs/lab1701_cloud_deploy) | Next.js frontend, FastAPI backend, Dockerfile, cloud commands, answers |
| 17.2 CI/CD | [lab1702_cicd](D:/Fork/fordanila/labs/lab1702_cicd) | GitHub Actions, Terraform, deploy scripts, answers |

## Локальная проверка

```powershell
powershell -ExecutionPolicy Bypass -File scripts\verify-local.ps1
```

Скрипт проверяет:

- Python unit tests для доступных частей.
- Bandit для исправленного Flask-приложения.
- Node.js syntax check для Express-файлов.
- JSON-файлы Airtable/GigaChat.
- Наличие ETL-графиков и SQLite-базы.
- Наличие Dockerfile для каждой лабораторной.

## Docker images

Каждая лабораторная теперь имеет свой Docker image. Общая инструкция: [DOCKER.md](D:/Fork/fordanila/DOCKER.md).

Сборка всех образов:

```powershell
powershell -ExecutionPolicy Bypass -File scripts\build-images.ps1
```

Или:

```bash
docker buildx bake
```

Дальше достаточно передать переменные окружения из соответствующего `.env.example` через `--env-file` или `-e`.

Проверка `docker buildx bake --print` проходит. Для фактической сборки должен быть запущен Docker Desktop/daemon.

## Что уже было проверено

- Python tests: `15 passed`.
- Bandit после исправлений: `No issues identified`.
- Node syntax check: без ошибок.
- ETL: создана база [sales.db](D:/Fork/fordanila/labs/lab1501_etl/sales.db) и графики:
  - [category_revenue.png](D:/Fork/fordanila/labs/lab1501_etl/report/graphs/category_revenue.png)
  - [monthly_revenue.png](D:/Fork/fordanila/labs/lab1501_etl/report/graphs/monthly_revenue.png)
  - [category_share.png](D:/Fork/fordanila/labs/lab1501_etl/report/graphs/category_share.png)

## Что нужно сделать вручную для полной сдачи

Эти шаги требуют личных аккаунтов или запущенных сервисов:

- Сделать скриншоты в Vercel, Yandex Cloud, GitHub Actions, Airtable, MongoDB Atlas/Compass, Kafka UI.
- Заполнить реальные секреты в `.env`, GitHub Secrets, Vercel и Yandex Cloud.
- Выполнить реальные деплои в лабораторных 17.1 и 17.2.
- Запустить GigaChat API с личным `GIGACHAT_CREDENTIALS`.
- Запустить MongoDB/PostgreSQL/Kafka и сделать скриншоты результатов команд.

В каждой `report/screenshots/README.md` указано, какие скриншоты положить.
