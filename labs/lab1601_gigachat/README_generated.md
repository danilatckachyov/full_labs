# Generated Code Module

Модуль `generated_code.py` содержит три функции, подготовленные для лабораторной работы:

- `validate_email(email)` проверяет формат email и доменную часть.
- `sort_by_key(data, key, reverse)` сортирует коллекцию словарей по заданному ключу.
- `timer(func)` измеряет время выполнения функции и сохраняет метаданные исходной функции через `functools.wraps`.

## Запуск тестов

```bash
pytest tests/test_generated_code.py tests/test_refactored.py
```

