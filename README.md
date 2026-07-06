# Personal Expense Tracker

A simple command-line Personal Expense Tracker built using Python and SQLite. It allows users to store, manage, filter, and analyze daily expenses directly from the terminal.

This project was built to practice Python fundamentals, SQL queries, database operations, input validation, and working with persistent data.

## Features

* Add a new expense
* View all expenses
* Delete an expense by ID
* Filter expenses by category
* Calculate total spending
* View category-wise spending summary
* View monthly spending summary
* Store expenses permanently using SQLite
* Validate amount, category, and date inputs
* Handle empty records and invalid menu choices
* Display expenses in a clean terminal format

## Expense Categories

The application currently supports the following categories:

* Food
* Travel
* Shopping
* Education
* Entertainment
* Bills
* Other

## Technologies Used

* Python
* SQLite
* Python `sqlite3` module
* Python `datetime` module

No external libraries or frameworks are required.

## Project Structure

```text
personal-expense-tracker-python/
│
├── expense_tracker.py
├── README.md
└── expenses.db
```

The `expenses.db` file is created automatically when the program runs for the first time.

## Database Structure

The project uses an SQLite database with an `expenses` table.

| Column      | Type    | Description                       |
| ----------- | ------- | --------------------------------- |
| id          | INTEGER | Unique auto-generated expense ID  |
| description | TEXT    | Description of the expense        |
| amount      | REAL    | Expense amount                    |
| category    | TEXT    | Expense category                  |
| date        | TEXT    | Expense date in YYYY-MM-DD format |

## How to Run

### 1. Clone the repository

```bash
git clone <your-repository-url>
```

### 2. Open the project directory

```bash
cd personal-expense-tracker-python
```

### 3. Run the program

```bash
python expense_tracker.py
```

If your system uses `python3`, run:

```bash
python3 expense_tracker.py
```

## Example Menu

```text
PERSONAL EXPENSE TRACKER

1. Add Expense
2. View All Expenses
3. Delete Expense
4. Filter by Category
5. Total Spending
6. Category-wise Summary
7. Monthly Summary
8. Exit

Enter your choice:
```

## Example Expense Data

```text
ID   Description              Amount      Category          Date
---------------------------------------------------------------------------
1    Lunch                    250.00      Food              2026-07-01
2    Bus Ticket               120.00      Travel            2026-07-02
3    Python Book              599.00      Education         2026-07-03
```

## Concepts Practiced

This project helped me practice:

* Python functions
* Loops and conditional statements
* Lists and constants
* Exception handling with `try/except`
* Input validation
* SQLite database connectivity
* SQL `INSERT`, `SELECT`, and `DELETE` operations
* Parameterized SQL queries
* SQL aggregate functions such as `SUM()`
* SQL `GROUP BY` and `ORDER BY`
* Date validation using `datetime`
* Persistent local data storage
* Basic CLI application design

## Future Improvements

Possible improvements for future versions:

* Update existing expenses
* Search expenses by date range
* Add monthly budgets
* Export expense data to CSV
* Add spending limits for categories
* Improve reporting and analytics

## Author

**Lakshya**

Civil Engineering Student at IIT Bhubaneswar
Learning Software Engineering, Python, Data Structures and Algorithms, SQL, and Backend Development
