from backend import db_helper

def test_fetch_expenses_for_date():
    expense = db_helper.fetch_expenses_for_date('2024-08-15')

    assert len(expense) == 1
    assert expense[0]['amount'] == 10
    assert expense[0]['category'] == 'Shopping'
    assert expense[0]['notes'] == 'Bought potatoes'


def test_fetch_expenses_for_date_invalid():
    expense = db_helper.fetch_expenses_for_date('9999-08-07')

    assert len(expense) == 0

def test_fetch_expenses_for_invalid_range():
    expense = db_helper.get_expenses_between_dates('2025-09-09','2025-10-09')

    assert len(expense) == 0
