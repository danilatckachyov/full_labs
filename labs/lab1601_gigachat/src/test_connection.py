"""Проверка подключения к GigaChat."""

from gigachat_client import GigaChatAssistant


if __name__ == "__main__":
    assistant = GigaChatAssistant()
    print(assistant.chat("Привет! Ты работаешь?"))

