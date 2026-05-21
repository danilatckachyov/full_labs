FROM python:3.12-slim

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV LAB_MODE=validate
ENV OUTPUT_DIR=/app/output

COPY . .
RUN mkdir -p /app/output

CMD ["python", "docker-entrypoint.py"]

