import json
import csv
from datetime import datetime
from models import Category, Transaction


FILE_NAME = "finances.json"
CSV_FILE_NAME = "transactions.csv"


def save_data(finance_manager):

    data = {
        "categories": [
            category.name
            for category in finance_manager.categories
        ],
        "transactions": [
            {
                "title": transaction.title,
                "amount": transaction.amount,
                "category": transaction.category.name,
                "transaction_type": transaction.transaction_type,
                "date": transaction.date.strftime("%d/%m/%Y")
            }
            for transaction in finance_manager.transactions
        ]
    }

    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)


def load_data(finance_manager):

    try:

        with open(FILE_NAME, "r", encoding="utf-8") as file:
            data = json.load(file)

        for category_name in data.get("categories", []):
            finance_manager.add_category(category_name)

        for transaction_data in data.get("transactions", []):

            transaction_date = transaction_data.get("date")

            if transaction_date is not None:
                transaction_date = datetime.strptime(
                    transaction_date, "%d/%m/%Y"
                ).date()

            finance_manager.add_transaction(
                transaction_data["title"],
                transaction_data["amount"],
                transaction_data["category"],
                transaction_data["transaction_type"],
                transaction_date
            )

    except FileNotFoundError:
        pass

    except json.JSONDecodeError:
        raise ValueError("The finance file contains invalid JSON.")


def export_to_csv(finance_manager):

    with open(
        CSV_FILE_NAME,
        "w",
        newline="",
        encoding="utf-8-sig"
    ) as file:

        writer = csv.writer(file)

        writer.writerow([
            "Title",
            "Amount",
            "Transaction Type",
            "Category",
            "Date"
        ])

        for transaction in finance_manager.transactions:

            writer.writerow([
                transaction.title,
                transaction.amount,
                transaction.transaction_type,
                transaction.category.name,
                transaction.date.strftime("%d/%m/%Y")
            ])

    return CSV_FILE_NAME
