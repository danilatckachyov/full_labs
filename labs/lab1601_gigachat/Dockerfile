FROM python:3.12-slim

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV LAB_MODE=test
ENV GIGACHAT_SCOPE=GIGACHAT_API_PERS
ENV GIGACHAT_MODEL=GigaChat-2
ENV GIGACHAT_VERIFY_SSL_CERTS=False

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["python", "docker-entrypoint.py"]

