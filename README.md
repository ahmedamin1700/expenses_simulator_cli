# 💸 Expense Tracker CLI

This is a simple command-line interface (CLI) application built in Python for tracking daily and monthly personal expenses. It's the first project in my 6-month Data Science roadmap, focusing on Python fundamentals, file handling, and robust data management.

## ✨ Features

* **Add Expense:** Records a new expense with date, category, amount, and description.
* **Data Validation:** Ensures the expense amount is a positive number before recording.
* **View Expenses:** Displays all recorded expenses in a formatted list.
* **Monthly Summary:** Calculates the total spending for the current month and provides a breakdown of spending per category.
* **Persistent Storage:** Data is stored and retrieved from a simple `expenses.csv` file, ensuring data is saved between sessions.

## 🛠️ Tech Stack & Setup

* **Language:** Python 3.11+
* **Environment Manager:** `uv` (or Conda)
* **Libraries:** Standard Library (`datetime`, `csv`)
* **Version Control:** Git

### 🚀 Local Setup

1. **Clone the Repository:**

    ```bash
    git clone <YOUR_GITHUB_REPO_URL>
    cd Expense_Tracker_CLI
    ```

2. **Create and Activate Virtual Environment (using uv):**

    ```bash
    uv venv
    source .venv/bin/activate
    ```

3. **Run the Application:**

    ```bash
    python expense_tracker.py
    ```

## ✍️ Code Structure

The application is built using a single `ExpenseTracker` class to demonstrate good Object-Oriented Programming (OOP) principles and encapsulation.

| Method | Purpose |
| :--- | :--- |
| `__init__` | Initializes the tracker, loads data from CSV, and handles file non-existence. |
| `add_expense` | Handles user input (with validation) and appends data to the internal list. |
| `summarize_monthly` | Filters expenses by the current month and calculates totals using native Python types. |
| `_read_from_csv` | **CRITICAL:** Reads CSV strings, converts `Date` to `date` objects, and `Amount` to `float`s. |
| `_write_to_csv` | Saves all in-memory data back to CSV, converting `date` objects back to a string format. |
| `main()` | Provides the command-line interface menu loop. |

## 🧠 Key Learnings

* **Data Type Consistency:** Learned the importance of converting all data from the CSV (which is string-based) into appropriate Python native types (`float`, `date`) immediately upon reading, and converting back to strings only when writing. This prevents errors in calculation and comparison.
* **Robust Input:** Implemented `try...except ValueError` for user input to handle non-numeric entries gracefully.
* **File I/O Safety:** Used the `with open(...)` context manager for secure and automatic file resource management.
* **Clean Dictionary Logic:** Utilized the `dict.get(key, default_value)` pattern for concisely calculating category sums.

---
