# Expense Tracker

A small FastAPI service for tracking expenses. Uses an in-memory repository (no database).

## Structure

```
app/
  api/         # FastAPI routers
  models/      # Pydantic models
  services/    # Repository / business logic
  main.py      # App factory
tests/         # pytest tests
```

## Setup

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Also requires `httpx` for the test client:

```powershell
pip install httpx
```

## Run

```powershell
uvicorn app.main:app --reload
```

Then open http://127.0.0.1:8000/docs for the interactive API.

## API

Base path: `/expenses`

| Method | Path              | Description       |
|--------|-------------------|-------------------|
| GET    | `/expenses`       | List expenses     |
| POST   | `/expenses`       | Create expense    |
| GET    | `/expenses/{id}`  | Get one expense   |
| PUT    | `/expenses/{id}`  | Update expense    |
| DELETE | `/expenses/{id}`  | Delete expense    |

Example body:

```json
{
  "amount": 12.50,
  "category": "food",
  "description": "lunch",
  "date": "2026-05-26"
}
```

## Test

```powershell
pytest
```

## Lint / Format

```powershell
ruff check .
ruff format .
```

## Notes

- Data is held in memory and resets on restart.
- Database persistence and authentication are intentionally not included — ask if you need them.
