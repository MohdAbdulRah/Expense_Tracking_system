from fastapi import FastAPI
from datetime import date
from. import db_helper
from typing import List
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

class Expense(BaseModel):
    amount : float
    category : str
    notes : str

class DateRange(BaseModel):
    start_date : date
    end_date : date

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # dev ke liye sab allow
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/expenses/{expense_date}",response_model=List[Expense])
def get_expenses(expense_date : date):
    expenses = db_helper.fetch_expenses_for_date(expense_date)
    return expenses

@app.post("/expenses/{expense_date}")
def post_expenses(expense_date : date,expenses : List[Expense]):
    db_helper.delete_expense(expense_date)
    for expense in expenses:
         db_helper.insert_expense(expense_date,expense.amount,expense.category,expense.notes)
    return {"message": "Expense added successfully"}

@app.post("/analytics")
def get_analytics(DateRange : DateRange):
    expenses = db_helper.get_expenses_between_dates(DateRange.start_date,DateRange.end_date)
    return expenses

@app.get("/analytics_by_month")
def get_analytics_by_month():
    expenses = db_helper.get_expenses_by_months()
    return expenses



