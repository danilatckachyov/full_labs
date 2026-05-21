FROM python:3.12-slim

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV LAB_MODE=run
ENV CSV_PATH=/app/data/sales.csv
ENV DB_PATH=/app/output/sales.db
ENV REPORT_DIR=/app/output/report

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .
RUN mkdir -p /app/output

CMD ["python", "docker-entrypoint.py"]

