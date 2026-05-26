from datetime import date
from uuid import uuid4

import pytest

from app.models.expense import ExpenseCreate, ExpenseUpdate
from app.services.repository import (
    ExpenseNotFoundError,
    InMemoryExpenseRepository,
)


def _make(**overrides) -> ExpenseCreate:
    data = {
        "amount": 10.0,
        "category": "food",
        "description": "snack",
        "date": date(2026, 5, 26),
    }
    data.update(overrides)
    return ExpenseCreate(**data)


def test_create_assigns_id() -> None:
    repo = InMemoryExpenseRepository()
    e = repo.create(_make())
    assert e.id is not None
    assert repo.get(e.id) == e


def test_update_partial() -> None:
    repo = InMemoryExpenseRepository()
    e = repo.create(_make())
    updated = repo.update(e.id, ExpenseUpdate(amount=42.0))
    assert updated.amount == 42.0
    assert updated.category == "food"


def test_delete() -> None:
    repo = InMemoryExpenseRepository()
    e = repo.create(_make())
    repo.delete(e.id)
    with pytest.raises(ExpenseNotFoundError):
        repo.get(e.id)


def test_missing_raises() -> None:
    repo = InMemoryExpenseRepository()
    with pytest.raises(ExpenseNotFoundError):
        repo.get(uuid4())
