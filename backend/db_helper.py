import mysql.connector
from contextlib import contextmanager

from .logging_setup import setuplogger



# Example usage
# logger.debug("Debug message")

logger = setuplogger(name="db_helper",file='server.log')

@contextmanager
def get_cursor(commit=False):
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Rahman@2005",
        database="expense_manager"
    )

    if connection.is_connected():
        print("Connected")
    else:
        print("Not Connected")

    cursor = connection.cursor(dictionary=True)
    yield cursor

    if commit:
        connection.commit()
    cursor.close()
    connection.close()

def get_expenses():
    with get_cursor() as cursor:
        cursor.execute('SELECT * FROM expenses')
        expenses = cursor.fetchall()
        return expenses

  

def fetch_expenses_for_date(expense_date):
    with get_cursor() as cursor:
        cursor.execute(f"SELECT * FROM expenses WHERE expense_date = '{expense_date}'")
        expenses = cursor.fetchall()
        logger.info(f"Fetched expenses for the date '{expense_date}'")
        return expenses
  

def insert_expense(expense_date,amount,category,notes):
    with get_cursor(commit=True) as cursor:
        cursor.execute(f"INSERT INTO expenses (expense_date,amount,category,notes) VALUES ('{expense_date}',{amount},'{category}','{notes}')")
        # cursor.connection.commit()
        logger.info(f"Inserted expenses for the date '{expense_date}'")
        print("Expense added successfully")

def delete_expense(expense_date):
    with get_cursor(commit=True) as cursor:
        cursor.execute(f"DELETE FROM expenses WHERE expense_date = '{expense_date}'")
        logger.info(f"Deleted expenses for the date '{expense_date}'")
        print("Expense deleted Successfully")

def get_expenses_between_dates(expense_start_date,expense_end_date):
    with get_cursor() as cursor:
        cursor.execute(f"SELECT sum(amount) AS total,category FROM expenses WHERE expense_date BETWEEN '{expense_start_date}' AND '{expense_end_date}' GROUP BY category")
        logger.info(f"Fetched expenses between dates '{expense_start_date}' and '{expense_end_date}' and total sum for each category")
        expenses = cursor.fetchall()
        return expenses
    
def get_expenses_by_months():
    with get_cursor() as cursor:
        cursor.execute("SELECT sum(amount) AS Total,MONTHNAME(expense_date) AS month_name FROM expenses GROUP BY month_name")
        logger.info("Fetched Expenses By mOnth")
        expenses = cursor.fetchall()
        return expenses

if __name__ == '__main__':
    get_expenses_between_dates('2024-08-01','2024-08-05')
    