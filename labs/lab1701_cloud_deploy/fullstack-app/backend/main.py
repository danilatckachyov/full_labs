from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from config import settings
from database import Base, engine
from models import Book
from routers import router as books_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(title="Book API", version="1.0.0", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(books_router)


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post("/seed")
def seed():
    from database import SessionLocal

    db = SessionLocal()
    try:
        if db.query(Book).count() == 0:
            db.add_all(
                [
                    Book(title="Книга SQL", author="D. K.", genre="database", pages=450, isbn="9781234567890"),
                    Book(title="Книга Python", author="I. P.", genre="programming", pages=520, isbn="9781234567891"),
                ]
            )
            db.commit()
        return {"seeded": True}
    finally:
        db.close()
