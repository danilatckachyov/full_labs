# Лабораторная 15.2: Apache Kafka

## Структура

```text
docker-compose.yml
src/
├── producer.py
├── consumer.py
└── windowed_consumer.py
scripts/
├── create_topic.sh
└── run_demo.sh
report/answers.md
```

## Запуск

```bash
docker compose up -d
bash scripts/create_topic.sh
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python src/consumer.py
python src/producer.py
```

Kafka UI будет доступен на `http://localhost:8080`.

