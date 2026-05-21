"""Клиент для работы с GigaChat API в задачах разработки."""

from __future__ import annotations

import json
import os
from typing import Any

from dotenv import load_dotenv

try:
    from gigachat import GigaChat
except ImportError:  # pragma: no cover
    GigaChat = None


load_dotenv()


class GigaChatAssistant:
    """Ассистент на основе GigaChat для генерации, рефакторинга и анализа кода."""

    def __init__(self) -> None:
        if GigaChat is None:
            raise ImportError("Установите пакет gigachat: pip install gigachat")

        self.credentials = os.getenv("GIGACHAT_CREDENTIALS")
        if not self.credentials:
            raise RuntimeError("GIGACHAT_CREDENTIALS is not set")

        self.scope = os.getenv("GIGACHAT_SCOPE", "GIGACHAT_API_PERS")
        self.model = os.getenv("GIGACHAT_MODEL", "GigaChat-2")
        self.verify_ssl = os.getenv("GIGACHAT_VERIFY_SSL_CERTS", "False").lower() == "true"
        self.client = GigaChat(
            credentials=self.credentials,
            scope=self.scope,
            model=self.model,
            verify_ssl_certs=self.verify_ssl,
        )

    @staticmethod
    def _extract_content(response: Any) -> str:
        return response.choices[0].message.content

    @staticmethod
    def _strip_markdown_block(text: str, language: str = "python") -> str:
        stripped = text.strip()
        if not stripped.startswith("```"):
            return stripped
        body = stripped.split("```", 2)[1].strip()
        if body.startswith(language):
            body = body[len(language):].strip()
        elif body.startswith("json"):
            body = body[4:].strip()
        return body

    def generate_code(self, description: str, language: str = "python") -> str:
        """Генерирует код по текстовому описанию."""
        prompt = f"""
Ты — эксперт по разработке на {language}. Напиши код для задачи:

{description}

Требования:
- аннотации типов;
- docstring;
- понятные имена;
- обработка ошибок;
- верни только код без пояснений.
"""
        response = self.client.chat(prompt)
        return self._strip_markdown_block(self._extract_content(response), language)

    def refactor_code(self, code: str, requirements: str) -> str:
        """Рефакторит существующий код по требованиям."""
        prompt = f"""
Проведи рефакторинг кода согласно требованиям.

Исходный код:
```python
{code}
```

Требования:
{requirements}

Верни только отрефакторенный код без пояснений.
"""
        response = self.client.chat(prompt)
        return self._strip_markdown_block(self._extract_content(response), "python")

    def generate_tests(self, code: str, framework: str = "pytest") -> str:
        """Генерирует тесты для переданного кода."""
        prompt = f"""
Напиши тесты на {framework} для кода:
```python
{code}
```

Покрой позитивные, негативные и граничные сценарии. Верни только код.
"""
        response = self.client.chat(prompt)
        return self._strip_markdown_block(self._extract_content(response), "python")

    def generate_documentation(self, code: str, doc_type: str = "docstring") -> str:
        """Генерирует docstring или README для кода."""
        prompt = (
            f"Добавь Google Style docstring в код:\n```python\n{code}\n```"
            if doc_type == "docstring"
            else f"Создай README для кода:\n```python\n{code}\n```"
        )
        response = self.client.chat(prompt)
        return self._strip_markdown_block(self._extract_content(response), "python")

    def analyze_code(self, code: str) -> dict[str, list[str]]:
        """Анализирует код и возвращает JSON-структуру с проблемами."""
        prompt = f"""
Проанализируй код и верни только JSON:
```python
{code}
```

Формат:
{{
  "quality_issues": [],
  "readability_issues": [],
  "security_issues": [],
  "performance_issues": [],
  "suggestions": []
}}
"""
        response = self.client.chat(prompt)
        raw = self._strip_markdown_block(self._extract_content(response), "json")
        try:
            return json.loads(raw)
        except json.JSONDecodeError:
            return {"quality_issues": ["Не удалось распарсить JSON"], "raw_response": [raw]}

    def chat(self, message: str, system_prompt: str | None = None) -> str:
        """Отправляет простой чат-запрос."""
        full_prompt = f"{system_prompt}\n\nПользователь: {message}\nАссистент:" if system_prompt else message
        response = self.client.chat(full_prompt)
        return self._extract_content(response)


if __name__ == "__main__":
    assistant = GigaChatAssistant()
    print(assistant.chat("Привет! Ты работаешь?"))

