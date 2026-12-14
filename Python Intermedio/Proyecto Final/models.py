from datetime import date


class Category:

    def __init__(self, name):
        self.name = name


class Transaction:

    def __init__(
        self,
        title,
        amount,
        category,
        transaction_type,
        transaction_date=None
    ):
        self.title = title
        self.amount = amount
        self.category = category
        self.transaction_type = transaction_type

        if transaction_date is None:
            transaction_date = date.today()

        self.date = transaction_date

