# Manual Yandex Cloud deployment

```bash
yc init
yc container registry create --name book-api-registry
REGISTRY_ID=$(yc container registry get book-api-registry --format json | jq -r '.id')
yc container registry configure-docker

cd backend
docker build -t book-api:latest .
docker tag book-api:latest cr.yandex/$REGISTRY_ID/book-api:latest
docker push cr.yandex/$REGISTRY_ID/book-api:latest

yc managed-postgresql cluster create \
  --name book-db-cluster \
  --environment production \
  --network-name default \
  --zone ru-central1-a \
  --resource-preset s2.micro \
  --disk-size 10 \
  --disk-type network-ssd \
  --postgresql-version 15 \
  --user name=bookuser,password=REPLACE_WITH_DB_PASSWORD \
  --database name=bookdb

DB_HOST=$(yc managed-postgresql cluster get book-db-cluster --format json | jq -r '.hosts[0].name')

yc serverless container create --name book-api-container
yc serverless container revision deploy \
  --container-name book-api-container \
  --image cr.yandex/$REGISTRY_ID/book-api:latest \
  --cores 1 \
  --memory 512MB \
  --execution-timeout 30s \
  --concurrency 10 \
  --environment DATABASE_URL="postgresql://bookuser:REPLACE_WITH_DB_PASSWORD@$DB_HOST:5432/bookdb",CORS_ORIGINS="https://portfolio-site.vercel.app"
```
