# Лабораторная 16.1: GigaChat

## Структура

```text
src/
├── gigachat_client.py
├── generated_code.py
├── bad_code.py
├── refactored_code.py
└── test_connection.py
tests/
├── test_generated_code.py
└── test_refactored.py
report/
├── analysis.json
└── answers.md
```

## Настройка

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

Заполните `GIGACHAT_CREDENTIALS` в `.env`, затем:

```bash
python src/test_connection.py
pytest
```

