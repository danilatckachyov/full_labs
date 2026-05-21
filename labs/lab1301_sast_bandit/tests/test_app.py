import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
os.environ["API_KEY"] = "PLACEHOLDER_TEST_API_KEY"

from app import app, init_db  # noqa: E402


def test_get_user_rejects_injection_payload():
    init_db()
    client = app.test_client()
    response = client.get("/user?id=1 OR 1=1")
    assert response.status_code == 400


def test_search_uses_parameterized_query():
    init_db()
    client = app.test_client()
    response = client.get("/search?username=admin")
    assert response.status_code == 200
    assert response.get_json()[0]["username"] == "admin"


def test_execute_blocks_unknown_command():
    client = app.test_client()
    response = client.get("/execute?cmd=ls")
    assert response.status_code == 403
