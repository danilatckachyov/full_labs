# Лабораторная 15.1: ETL на Python

## Структура

```text
data/sales.csv
src/etl_pipeline.py
tests/test_etl.py
report/answers.md
report/graphs/       # создается при запуске
```

## Запуск

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python src/etl_pipeline.py
```

После запуска появятся `sales.db`, таблицы `sales_cleaned` и `sales_aggregated`, а также PNG-графики в `report/graphs`.

