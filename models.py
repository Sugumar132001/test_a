from sqlalchemy import Integer, String, Float, DateTime
from sqlalchemy.orm import Mapped, mapped_column
from datetime import datetime

from database import Base




class Expense(Base):
    __tablename__ = "expenses"
    expense_id: Mapped[int] = mapped_column(Integer, primary_key = True, index= True)
    name: Mapped[str] = mapped_column(String, nullable =False)
    amount: Mapped[float] = mapped_column(Float, nullable = False)
    category: Mapped[str] = mapped_column(String, nullable= False)
    created_at: Mapped[datetime] = mapped_column(DateTime, default = datetime.utcnow) 