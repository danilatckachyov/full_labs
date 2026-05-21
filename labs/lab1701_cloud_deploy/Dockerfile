FROM python:3.12-slim

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV DATABASE_URL=sqlite:///./bookdb.sqlite3
ENV CORS_ORIGINS=http://localhost:3000
ENV PORT=8000

COPY fullstack-app/backend/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY fullstack-app/backend/ .
COPY fullstack-app/frontend/package.json /opt/frontend/package.json
COPY fullstack-app/frontend/vercel.json /opt/frontend/vercel.json

EXPOSE 8000

CMD ["sh", "-c", "uvicorn main:app --host 0.0.0.0 --port ${PORT}"]

