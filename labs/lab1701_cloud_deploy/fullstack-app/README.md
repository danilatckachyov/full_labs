# Fullstack App: Vercel + Yandex Cloud

## Frontend

```bash
cd frontend
npm install
npm run build
vercel --prod
```

## Backend

```bash
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload
docker build -t book-api:latest .
```

## Production variables

```env
DATABASE_URL=postgresql://bookuser:password@host:6432/bookdb
CORS_ORIGINS=https://portfolio-site.vercel.app
NEXT_PUBLIC_API_URL=https://your-container-url.cloud.yandex.net
```

