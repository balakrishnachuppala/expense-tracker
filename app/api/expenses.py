from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status

from app.models.expense import Expense, ExpenseCreate, ExpenseUpdate
from app.services.repository import (
    ExpenseNotFoundError,
    InMemoryExpenseRepository,
    get_repository,
)

router = APIRouter(prefix="/expenses", tags=["expenses"])


@router.get("", response_model=list[Expense])
def list_expenses(
    repo: InMemoryExpenseRepository = Depends(get_repository),
) -> list[Expense]:
    return repo.list()


@router.post("", response_model=Expense, status_code=status.HTTP_201_CREATED)
def create_expense(
    payload: ExpenseCreate,
    repo: InMemoryExpenseRepository = Depends(get_repository),
) -> Expense:
    return repo.create(payload)


@router.get("/{expense_id}", response_model=Expense)
def get_expense(
    expense_id: UUID,
    repo: InMemoryExpenseRepository = Depends(get_repository),
) -> Expense:
    try:
        return repo.get(expense_id)
    except ExpenseNotFoundError as e:
        raise HTTPException(status_code=404, detail="Expense not found") from e


@router.put("/{expense_id}", response_model=Expense)
def update_expense(
    expense_id: UUID,
    payload: ExpenseUpdate,
    repo: InMemoryExpenseRepository = Depends(get_repository),
) -> Expense:
    try:
        return repo.update(expense_id, payload)
    except ExpenseNotFoundError as e:
        raise HTTPException(status_code=404, detail="Expense not found") from e


@router.delete("/{expense_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_expense(
    expense_id: UUID,
    repo: InMemoryExpenseRepository = Depends(get_repository),
) -> None:
    try:
        repo.delete(expense_id)
    except ExpenseNotFoundError as e:
        raise HTTPException(status_code=404, detail="Expense not found") from e
