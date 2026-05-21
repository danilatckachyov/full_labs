import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
os.environ["DATABASE_URL"] = "sqlite:///:memory:"

from fastapi.testclient import TestClient  # noqa: E402
from database import Base, engine  # noqa: E402
from main import app  # noqa: E402


client = TestClient(app)


def setup_function():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)


def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_create_and_get_book():
    payload = {
        "title": "Test Book",
        "author": "Test Author",
        "genre": "fiction",
        "publication_year": 2024,
        "pages": 100,
        "isbn": "9781234567890",
    }
    created = client.post("/api/v1/books", json=payload)
    assert created.status_code == 201
    book_id = created.json()["id"]
    fetched = client.get(f"/api/v1/books/{book_id}")
    assert fetched.status_code == 200
    assert fetched.json()["title"] == "Test Book"

