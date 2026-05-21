FROM python:3.12-slim

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV KAFKA_ROLE=producer
ENV KAFKA_BOOTSTRAP_SERVERS=host.docker.internal:9092
ENV KAFKA_TOPIC=orders
ENV KAFKA_GROUP_ID=order_stats_group

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["python", "docker-entrypoint.py"]

