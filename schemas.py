from pydantic import BaseModel
from datetime import datetime

class ExpenseCreate(BaseModel):
    name: str
    amount: float
    category: str

class ExpenseResponse(BaseModel):
    expense_id: int
    name: str
    amount: float
    category: str
    created_at: datetime

    class Config:
        from_attributes = True

class TotalsResponse(BaseModel):
    total_expense: float
    total_salary: float
    remaining_amount: float
    