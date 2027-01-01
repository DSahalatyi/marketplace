from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from app.db import get_db
from app.main import app

client = TestClient(app)


def test_health_is_ok_when_the_database_answers():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_health_fails_without_leaking_details_when_the_database_is_down():
    # Nothing listens on port 1.
    broken = create_engine("postgresql+psycopg://user:hunter2@127.0.0.1:1/none")
    app.dependency_overrides[get_db] = lambda: Session(broken)
    try:
        response = client.get("/health")
    finally:
        app.dependency_overrides.clear()

    assert response.status_code == 503
    assert response.json() == {"detail": "Database unavailable"}
