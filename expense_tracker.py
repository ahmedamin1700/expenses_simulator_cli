# expense_tracker.py
from datetime import date, datetime
import csv


class ExpenseTracker:
    """
    ExpenseTracker class
    """

    def __init__(self, filename: str):
        self.filename = filename
        self.expenses = []
        self._read_from_csv()

    def add_expense(self):
        category = input("Enter expense category: ")

        while True:
            try:
                amount = float(input("Enter expense amount: "))
                if amount <= 0:
                    raise ValueError("Amount must be positive.")
                break
            except ValueError as e:
                print(f"Invalid input: {e}. Please enter a positive number.")

        description = input("Enter expense description -(optional)- :  ")

        expense = {
            "Date": date.today(),
            "Category": category,
            "Amount": amount,
            "Description": description,
        }
        self.expenses.append(expense)
        self._write_to_csv()

    def view_expenses(self):
        print("\n--- All Expenses ---\n")
        for expense in self.expenses:
            print(
                f"{expense['Date']}: {expense['Category']}\t\t{expense['Amount']}\n{expense['Description']}"
            )

    def summarize_monthly(self):
        today = date.today()
        today_month = today.month
        today_year = today.year

        total_spending = 0
        spending_per_category = {}

        for expense in self.expenses:
            expense_date = expense["Date"]

            if expense_date.year == today_year and expense_date.month == today_month:
                amount = expense["Amount"]
                category = expense["Category"]

                total_spending += amount
                spending_per_category[category] = (
                    spending_per_category.get(category, 0.0) + amount
                )

        print(f"\n--- Summary for {today_year}-{today_month:02d} ---")
        print(f"Total Spending: ${total_spending:.2f}")
        for category, total in spending_per_category.items():
            print(f"- {category}: ${total:.2f}")

    def _read_from_csv(self):
        try:
            with open(self.filename, "r", newline="") as csvfile:
                reader = csv.DictReader(csvfile)
                for row in reader:
                    row["Date"] = datetime.strptime(row["Date"], "%Y-%m-%d").date()
                    row["Amount"] = float(row["Amount"])
                    self.expenses.append(row)
        except FileNotFoundError:
            print(f"Starting new tracking file: {self.filename}.")
        except Exception as e:
            print(f"Error reading CSV file: {e}")

    def _write_to_csv(self):
        with open(self.filename, "w", newline="") as csvfile:
            fieldnames = ["Date", "Category", "Amount", "Description"]
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

            writer.writeheader()
            for expense in self.expenses:
                writer.writerow(
                    {
                        "Date": expense["Date"].strftime("%Y-%m-%d"),
                        "Category": expense["Category"],
                        "Amount": expense["Amount"],
                        "Description": expense["Description"],
                    }
                )


def main():
    expenses = ExpenseTracker(filename="expenses.csv")

    while True:
        print("\n--- Expense Tracker CLI ---")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Summarize Monthly Spending")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ")

        if choice == "1":
            expenses.add_expense()
        elif choice == "2":
            expenses.view_expenses()
        elif choice == "3":
            expenses.summarize_monthly()
        elif choice == "4":
            print("Exiting...")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
