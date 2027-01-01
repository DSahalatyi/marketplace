# Marketplace

A demo shop with retail and wholesale modes. FastAPI backend, Next.js front end.

The sprint plan is in [PLAN.md](PLAN.md).

## Backend

Needs Python 3.12 and PostgreSQL 17 with a `marketplace` user and database. From `backend/` in PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements-dev.txt
Copy-Item .env.example .env
.venv\Scripts\python -m alembic upgrade head
.venv\Scripts\python -m uvicorn app.main:app --reload
```

The API runs at http://localhost:8000, with its documentation at http://localhost:8000/docs.

Run the same checks as a pull request:

```powershell
.venv\Scripts\python -m ruff check .
.venv\Scripts\python -m ruff format --check .
.venv\Scripts\python -m alembic check
.venv\Scripts\python -m pytest
```
