from fastapi import FastAPI, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from database import Base, engine, SessionLocal
from schemas import ExpenseCreate, ExpenseResponse, TotalsResponse
from crud import create_expense, get_all_expenses, get_expenses_by_month, get_total_expense

app = FastAPI(title = "Expense Management Application")


TOTAL_SALARY = 50000.0

async def get_db():
    async with SessionLocal() as db:
        yield db

@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

@app.post("/expenses", response_model = ExpenseResponse)
async def add_expense(expense: ExpenseCreate, db: AsyncSession = Depends(get_db)):
    return await create_expense(db, expense)


@app.get("/expenses", response_model = list[ExpenseResponse])
async def list_expenses(db: AsyncSession = Depends(get_db)):
    return await get_all_expenses(db)


@app.get("/expenses/month/{year}/{month}/", response_model = list[ExpenseResponse])
async def expenses_by_month(year:int, month:int,db: AsyncSession = Depends(get_db)):
    return await get_expenses_by_month(db, year, month)

@app.get("/total/", response_model = TotalsResponse)
async def totals(db: AsyncSession = Depends(get_db)):
    total_expense = await get_total_expense(db)
    return {"total_expense":total_expense, "total_salary": TOTAL_SALARY, "remaining_amount": TOTAL_SALARY - total_expense}



