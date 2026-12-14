from datetime import datetime, date
from models import Category, Transaction


class FinanceManager:

    def __init__(self):
        self.categories = []
        self.transactions = []

    def add_category(self, name):

        if not name or not name.strip():
            raise ValueError("Category name cannot be empty.")

        for category in self.categories:
            if category.name.lower() == name.strip().lower():
                raise ValueError("Category already exists.")

        category = Category(name.strip())
        self.categories.append(category)

        return category

    def add_transaction(self, title, amount, category_name, transaction_type, transaction_date=None):

        if not self.categories:
            raise ValueError("You must add a category first.")

        if not title or not title.strip():
            raise ValueError("Transaction title cannot be empty.")

        try:
            amount = float(amount)
        except (ValueError, TypeError):
            raise ValueError("Amount must be a valid number.")

        if amount <= 0:
            raise ValueError("Amount must be greater than zero.")

        if transaction_type not in ["income", "expense"]:
            raise ValueError("Invalid transaction type.")

        category = None

        for existing_category in self.categories:
            if existing_category.name == category_name:
                category = existing_category
                break

        if category is None:
            raise ValueError("Category does not exist.")

        # Validate transaction date
        if transaction_date is None:
            transaction_date = date.today()

        elif isinstance(transaction_date, str):
            try:
                transaction_date = datetime.strptime(
                    transaction_date, "%d/%m/%Y"
                ).date()
            except ValueError:
                raise ValueError("Invalid date format. Use dd/mm/yyyy.")

        if not isinstance(transaction_date, date):
            raise ValueError("Invalid transaction date.")

        if transaction_date > date.today():
            raise ValueError("Transaction date cannot be in the future.")

        transaction = Transaction(
            title.strip(),
            amount,
            category,
            transaction_type,
            transaction_date
        )

        self.transactions.append(transaction)

        return transaction

    def get_total_income(self):
        return sum(
            transaction.amount
            for transaction in self.transactions
            if transaction.transaction_type == "income"
        )

    def get_total_expenses(self):
        return sum(
            transaction.amount
            for transaction in self.transactions
            if transaction.transaction_type == "expense"
        )

    def get_balance(self):
        return self.get_total_income() - self.get_total_expenses()
    
    def get_transactions_by_date(self, start_date, end_date):

        if start_date > end_date:
            raise ValueError("Start date cannot be after end date.")

        return [
            transaction
            for transaction in self.transactions
            if start_date <= transaction.date <= end_date
        ]