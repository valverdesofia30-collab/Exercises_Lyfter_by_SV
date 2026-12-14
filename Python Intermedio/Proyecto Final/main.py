
import FreeSimpleGUI as sg

from logic_test import FinanceManager
from persistence import save_data, load_data, export_to_csv
from interfaces import create_window


def update_dashboard(finance_manager, window, transactions=None):

    if transactions is None:
        transactions = finance_manager.transactions

    income = finance_manager.get_total_income()
    expenses = finance_manager.get_total_expenses()
    balance = finance_manager.get_balance()

    window["-INCOME-TOTAL-"].update(f"₡{income:,.2f}")
    window["-EXPENSES-TOTAL-"].update(f"₡{expenses:,.2f}")
    window["-BALANCE-"].update(f"₡{balance:,.2f}")

    rows = []

    for transaction in transactions:

        title = transaction.title
        amount = f"₡{transaction.amount:,.2f}"

        transaction_type = getattr(
            transaction,
            "transaction_type",
            getattr(transaction, "type", "")
        )

        category = getattr(transaction, "category", "")
        category_name = getattr(category, "name", category)

        date = transaction.date

        if hasattr(date, "strftime"):
            date = date.strftime("%d/%m/%Y")

        rows.append([
            title,
            amount,
            transaction_type,
            category_name,
            date
        ])

    window["-TRANSACTIONS-"].update(values=rows)


def main():

    finance_manager = FinanceManager()

    load_data(finance_manager)

    window = create_window()

    update_dashboard(finance_manager, window)

    while True:

        event, values = window.read()

        if event == sg.WIN_CLOSED or event == "Exit":
            save_data(finance_manager)
            break

        elif event == "-ADD-CATEGORY-":

            category_name = values["-NEW-CATEGORY-"]

            if category_name:

                finance_manager.add_category(category_name)

                save_data(finance_manager)

                window["-CATEGORY-"].update(
                    values=[
                        category.name
                        for category in finance_manager.categories
                    ]
                )

                window["-NEW-CATEGORY-"].update("")

        elif event == "-ADD-":

            try:

                finance_manager.add_transaction(
                    values["-TITLE-"],
                    values["-AMOUNT-"],
                    values["-CATEGORY-"],
                    values["-TYPE-"],
                    values["-DATE-"] or None
                )

                save_data(finance_manager)

                update_dashboard(finance_manager, window)

                window["-TITLE-"].update("")
                window["-AMOUNT-"].update("")
                window["-DATE-"].update("")

            except ValueError as error:

                sg.popup_error(str(error))

        elif event == "-FILTER-":

            start_date = values["-START-DATE-"]
            end_date = values["-END-DATE-"]

            filtered_transactions = (
                finance_manager.get_transactions_by_date(
                    start_date,
                    end_date
                )
            )

            update_dashboard(
                finance_manager,
                window,
                filtered_transactions
            )

        elif event == "-SHOW-ALL-":

            window["-START-DATE-"].update("")
            window["-END-DATE-"].update("")

            update_dashboard(finance_manager, window)

        elif event == "-EXPORT-":

            try:

                file_name = export_to_csv(finance_manager)

                sg.popup(
                    "Transactions exported successfully!",
                    f"File: {file_name}"
                )

            except (OSError, ValueError) as error:

                sg.popup_error(
                    f"Error exporting transactions: {error}"
                )

    window.close()


if __name__ == "__main__":
    main()