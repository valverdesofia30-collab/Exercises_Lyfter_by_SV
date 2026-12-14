
import FreeSimpleGUI as sg

from models import Category, Transaction
from logic_test import FinanceManager
from persistence import save_data, load_data, export_to_csv


def create_window():

    layout = [

        [sg.Text("Personal Finance Manager", font=("Arial", 20, "bold"))],

        [sg.HorizontalSeparator()],

        [sg.Text("Add New Transaction", font=("Arial", 14, "bold"))],

        [sg.Text("Transaction title", size=(20, 1))],
        [sg.Input(key="-TITLE-", size=(30, 1))],

        [sg.Text("Amount", size=(20, 1))],
        [sg.Input(key="-AMOUNT-", size=(30, 1))],

        [sg.Text("Transaction type", size=(20, 1))],
        [sg.Combo(
            ["income", "expense"],
            key="-TYPE-",
            readonly=True,
            size=(27, 1)
        )],

        [sg.Text("Category", size=(20, 1))],
        [sg.Combo(
            [],
            key="-CATEGORY-",
            readonly=True,
            size=(27, 1)
        )],

        [sg.Text("New category", size=(20, 1))],
        [sg.Input(key="-NEW-CATEGORY-", size=(30, 1))],

        [sg.Button("Add Category", key="-ADD-CATEGORY-")],

        [sg.Text("Date (dd/mm/yyyy)", size=(20, 1))],
        [sg.Input(key="-DATE-", size=(30, 1))],

        [sg.Button("Add Transaction", key="-ADD-")],

        [sg.HorizontalSeparator()],

        [sg.Text("Financial Summary", font=("Arial", 14, "bold"))],

        [sg.Text("Total Income: ₡0", key="-INCOME-TOTAL-")],
        [sg.Text("Total Expenses: ₡0", key="-EXPENSES-TOTAL-")],
        [sg.Text("Balance: ₡0", key="-BALANCE-")],

        [sg.HorizontalSeparator()],

        [sg.Text("Transaction History", font=("Arial", 14, "bold"))],

        [sg.Text("Filter by date", font=("Arial", 12, "bold"))],

        [
            sg.Text("Start date (dd/mm/yyyy)"),
            sg.Input(key="-START-DATE-", size=(15, 1))
        ],

        [
            sg.Text("End date (dd/mm/yyyy)"),
            sg.Input(key="-END-DATE-", size=(15, 1))
        ],

        [
            sg.Button("Apply Filter", key="-FILTER-"),
            sg.Button("Show All", key="-SHOW-ALL-")
        ],

        [
            sg.Table(
                values=[],
                headings=["Title", "Amount", "Type", "Category", "Date"],
                key="-TRANSACTIONS-",
                auto_size_columns=True,
                justification="center",
                num_rows=8,
                expand_x=True
            )
        ],

        [sg.HorizontalSeparator()],

        [
            sg.Button(
                "EXPORT TO CSV",
                key="-EXPORT-",
                size=(25, 2),
                button_color=("white", "green"),
                font=("Arial", 12, "bold")
            )
        ],

        [sg.Button("Exit", size=(15, 1))]
    ]

    window = sg.Window(
        "Personal Finance Manager",
        [
            [
                sg.Column(
                    layout,
                    scrollable=True,
                    vertical_scroll_only=True,
                    expand_x=True,
                    expand_y=True,
                    size=(730, 800)
                )
            ]
        ],
        size=(780, 850),
        resizable=True,
        finalize=True
    )

    return window
