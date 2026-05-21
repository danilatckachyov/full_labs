#!/usr/bin/env bash
set -euo pipefail

: "${YC_REGISTRY_ID:?Set YC_REGISTRY_ID}"
: "${YC_CONTAINER_NAME:?Set YC_CONTAINER_NAME}"
: "${DB_URL:?Set DB_URL}"
: "${CORS_ORIGINS:?Set CORS_ORIGINS}"

docker build -t book-api:latest backend
docker tag book-api:latest "cr.yandex/${YC_REGISTRY_ID}/book-api:latest"
docker push "cr.yandex/${YC_REGISTRY_ID}/book-api:latest"

yc serverless container revision deploy \
  --container-name "$YC_CONTAINER_NAME" \
  --image "cr.yandex/${YC_REGISTRY_ID}/book-api:latest" \
  --cores 1 \
  --memory 512MB \
  --execution-timeout 30s \
  --concurrency 10 \
  --environment DATABASE_URL="$DB_URL",CORS_ORIGINS="$CORS_ORIGINS"

