from datetime import date as date_type
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class ExpenseBase(BaseModel):
    amount: float = Field(..., gt=0, description="Expense amount (must be > 0)")
    category: str = Field(..., min_length=1, max_length=64)
    description: str = Field("", max_length=500)
    date: date_type


class ExpenseCreate(ExpenseBase):
    pass


class ExpenseUpdate(BaseModel):
    amount: float | None = Field(None, gt=0)
    category: str | None = Field(None, min_length=1, max_length=64)
    description: str | None = Field(None, max_length=500)
    date: date_type | None = None


class Expense(ExpenseBase):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
