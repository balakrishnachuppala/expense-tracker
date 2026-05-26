from uuid import UUID, uuid4

from app.models.expense import Expense, ExpenseCreate, ExpenseUpdate


class ExpenseNotFoundError(Exception):
    pass


class InMemoryExpenseRepository:
    def __init__(self) -> None:
        self._items: dict[UUID, Expense] = {}

    def list(self) -> list[Expense]:
        return list(self._items.values())

    def get(self, expense_id: UUID) -> Expense:
        if expense_id not in self._items:
            raise ExpenseNotFoundError(str(expense_id))
        return self._items[expense_id]

    def create(self, data: ExpenseCreate) -> Expense:
        expense = Expense(id=uuid4(), **data.model_dump())
        self._items[expense.id] = expense
        return expense

    def update(self, expense_id: UUID, data: ExpenseUpdate) -> Expense:
        existing = self.get(expense_id)
        updated = existing.model_copy(update=data.model_dump(exclude_unset=True))
        self._items[expense_id] = updated
        return updated

    def delete(self, expense_id: UUID) -> None:
        if expense_id not in self._items:
            raise ExpenseNotFoundError(str(expense_id))
        del self._items[expense_id]

    def clear(self) -> None:
        self._items.clear()


_repository = InMemoryExpenseRepository()


def get_repository() -> InMemoryExpenseRepository:
    return _repository
