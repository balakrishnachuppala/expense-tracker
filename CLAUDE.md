# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commands

Environment uses `.venv` (Python 3.12 on Windows). Use the venv's executables directly to avoid activation issues in non-interactive shells.

- Run app: `.\.venv\Scripts\python.exe -m uvicorn app.main:app --reload`
- Run all tests: `.\.venv\Scripts\python.exe -m pytest`
- Run a single test: `.\.venv\Scripts\python.exe -m pytest tests/test_expenses_api.py::test_create_and_list`
- Lint: `.\.venv\Scripts\ruff.exe check .`
- Format: `.\.venv\Scripts\ruff.exe format .`

`httpx` is required by `fastapi.testclient.TestClient` but is not yet in `requirements.txt` — install with `pip install httpx` if tests fail on import.

## Architecture

Three-layer FastAPI app, in-memory only (no DB, no auth — ask before adding either).

- `app/models/expense.py` — Pydantic schemas. `ExpenseBase` is the shared shape; `ExpenseCreate` is the POST body; `ExpenseUpdate` has all-optional fields for partial updates (`PUT` uses `exclude_unset` semantics); `Expense` adds the server-assigned `UUID`.
- `app/services/repository.py` — `InMemoryExpenseRepository` owns a `dict[UUID, Expense]`. A **module-level singleton** is exposed via `get_repository()` and injected into routes through FastAPI `Depends`. Tests rely on this singleton: `conftest.py` calls `get_repository().clear()` around every test. If you replace the singleton with per-request instances, update the test fixture too. `ExpenseNotFoundError` is the layer's only domain exception; the API layer translates it to HTTP 404.
- `app/api/expenses.py` — Router mounted at `/expenses`. Routes are thin: validate → call repo → map `ExpenseNotFoundError` → HTTPException. No business logic here.
- `app/main.py` — `create_app()` factory wires the router and adds `/health`. Module-level `app = create_app()` is what uvicorn/TestClient import.

There is no `/` route — browser hitting `http://127.0.0.1:8000/` returns 404 by design. Use `/docs`, `/health`, or `/expenses`.

## Conventions

- Ruff config in `pyproject.toml` selects `E,F,I,B,UP,W` and **ignores B008** because FastAPI's `Depends()` default-arg pattern is intentional. Don't "fix" B008 by restructuring the dependency injection.
- Line length: 100. Target: py311.
