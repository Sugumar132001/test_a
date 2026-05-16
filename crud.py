from sqlalchemy import select, extract, func
from sqlalchemy.ext.asyncio import AsyncSession

from models import Expense
from schemas import ExpenseCreate

async def create_expense(db:AsyncSession, expense: ExpenseCreate):
    new_expense = Expense(**expense.model_dump())
    db.add(new_expense)
    await db.commit()
    await db.refresh(new_expense)
    return new_expense

async def get_all_expenses(db:AsyncSession):
    result = await db.execute(select(Expense))
    return result.scalars().all()

async def get_expenses_by_month(db:AsyncSession, year:int, month:int):
    result = await db.execute(select(Expense).where(
        extract("year", Expense.created_at) == year,
        extract("month", Expense.created_at) == month
    ))
    return result.scalars().all()

async def get_total_expense(db: AsyncSession):
    result = await db.execute(select(func.sum(Expense.amount)))
    return result.scalar() or 0
    