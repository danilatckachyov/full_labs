# Лабораторная 13.1: SAST с Bandit

## Структура

```text
src/
├── app.py              # Исправленное Flask-приложение
└── app_vulnerable.py   # Исходный уязвимый вариант для отчета Bandit "до"
tests/
└── test_app.py
report/
├── answers.md
├── bandit_before_sample.txt
└── bandit_after_expected.md
```

## Запуск

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
export API_KEY="REPLACE_WITH_API_KEY"
python src/app.py
```

## Проверка

```bash
pytest
bandit -r src/app_vulnerable.py -f txt
bandit -c .bandit src/app.py -f txt
```
