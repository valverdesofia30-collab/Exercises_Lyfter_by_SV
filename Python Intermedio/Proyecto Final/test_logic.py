import pytest
from datetime import date, timedelta
from logic_test import FinanceManager


@pytest.fixture
def finance_manager():
    return FinanceManager()

def test_add_category(finance_manager):

    category = finance_manager.add_category("Food")

    assert category.name == "Food"
    assert len(finance_manager.categories) == 1

def test_add_empty_category(finance_manager):

    with pytest.raises(ValueError):
        finance_manager.add_category("")

def test_add_duplicate_category(finance_manager):

    finance_manager.add_category("Food")

    with pytest.raises(ValueError):
        finance_manager.add_category("food")

def test_add_expense(finance_manager):

    finance_manager.add_category("Food")

    transaction = finance_manager.add_transaction(
        "Groceries",
        15000,
        "Food",
        "expense"
    )

    assert transaction.title == "Groceries"
    assert transaction.amount == 15000
    assert transaction.transaction_type == "expense"

def test_add_income(finance_manager):

    finance_manager.add_category("Salary")

    transaction = finance_manager.add_transaction(
        "Monthly salary",
        500000,
        "Salary",
        "income"
    )

    assert transaction.amount == 500000
    assert transaction.transaction_type == "income"

def test_transaction_without_categories(finance_manager):

    with pytest.raises(ValueError):
        finance_manager.add_transaction(
            "Groceries",
            15000,
            "Food",
            "expense"
        )

def test_negative_amount(finance_manager):

    finance_manager.add_category("Food")

    with pytest.raises(ValueError):
        finance_manager.add_transaction(
            "Groceries",
            -15000,
            "Food",
            "expense"
        )

def test_calculate_balance(finance_manager):

    finance_manager.add_category("Salary")
    finance_manager.add_category("Food")

    finance_manager.add_transaction(
        "Monthly salary",
        500000,
        "Salary",
        "income"
    )

    finance_manager.add_transaction(
        "Groceries",
        150000,
        "Food",
        "expense"
    )

    assert finance_manager.get_total_income() == 500000
    assert finance_manager.get_total_expenses() == 150000
    assert finance_manager.get_balance() == 350000 
    

def test_transaction_defaults_to_today(finance_manager):

    finance_manager.add_category("Food")

    transaction = finance_manager.add_transaction(
        "Groceries",
        15000,
        "Food",
        "expense"
    )

    assert transaction.date == date.today()


def test_transaction_accepts_custom_date(finance_manager):

    finance_manager.add_category("Food")

    transaction = finance_manager.add_transaction(
        "Groceries",
        15000,
        "Food",
        "expense",
        "15/05/2024"
    )

    assert transaction.date == date(2024, 5, 15)


def test_transaction_rejects_future_date(finance_manager):

    finance_manager.add_category("Food")

    future_date = (date.today() + timedelta(days=1)).strftime("%d/%m/%Y")

    with pytest.raises(ValueError):
        finance_manager.add_transaction(
            "Groceries",
            15000,
            "Food",
            "expense",
            future_date
        )


def test_transaction_rejects_invalid_date(finance_manager):

    finance_manager.add_category("Food")

    with pytest.raises(ValueError):
        finance_manager.add_transaction(
            "Groceries",
            15000,
            "Food",
            "expense",
            "31/02/2024"
        )


def test_filter_transactions_by_date(finance_manager):

    finance_manager.add_category("Food")

    finance_manager.add_transaction(
        "Breakfast",
        3000,
        "Food",
        "expense",
        "01/05/2024"
    )

    finance_manager.add_transaction(
        "Lunch",
        5000,
        "Food",
        "expense",
        "15/05/2024"
    )

    finance_manager.add_transaction(
        "Dinner",
        7000,
        "Food",
        "expense",
        "30/05/2024"
    )

    transactions = finance_manager.get_transactions_by_date(
        date(2024, 5, 10),
        date(2024, 5, 20)
    )

    assert len(transactions) == 1
    assert transactions[0].title == "Lunch"


def test_filter_transactions_includes_boundary_dates(finance_manager):

    finance_manager.add_category("Food")

    finance_manager.add_transaction(
        "Breakfast",
        3000,
        "Food",
        "expense",
        "01/05/2024"
    )

    finance_manager.add_transaction(
        "Lunch",
        5000,
        "Food",
        "expense",
        "15/05/2024"
    )

    transactions = finance_manager.get_transactions_by_date(
        date(2024, 5, 1),
        date(2024, 5, 15)
    )

    assert len(transactions) == 2


def test_filter_rejects_invalid_date_range(finance_manager):

    with pytest.raises(ValueError):
        finance_manager.get_transactions_by_date(
            date(2024, 5, 20),
            date(2024, 5, 10)
        )
