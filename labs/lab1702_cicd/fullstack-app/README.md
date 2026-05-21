# Fullstack Application with CI/CD

## CI/CD Pipeline

| Этап | Действие |
|------|----------|
| 1 | Тесты frontend |
| 2 | Тесты backend |
| 3 | Деплой frontend на Vercel |
| 4 | Сборка Docker image backend |
| 5 | Push в Yandex Container Registry |
| 6 | Деплой в Yandex Cloud Serverless Container |
| 7 | Health check и уведомление |

## Required GitHub Secrets

```text
VERCEL_TOKEN
VERCEL_ORG_ID
VERCEL_PROJECT_ID
YC_SA_KEY_JSON
YC_REGISTRY_ID
YC_CONTAINER_NAME
YC_FOLDER_ID
DB_URL
CORS_ORIGINS
```

## Terraform Secrets

```text
YC_CLOUD_ID
YC_FOLDER_ID
YC_NETWORK_ID
YC_SUBNET_ID
DB_PASSWORD
```

