import sqlite3
from datetime import datetime

DB_NAME = "expenses.db"

CATEGORIES = [
    "Food",
    "Travel",
    "Shopping",
    "Education",
    "Entertainment",
    "Bills",
    "Other"
]


def connect_db():
    return sqlite3.connect(DB_NAME)


def create_table(conn):
    conn.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            description TEXT NOT NULL,
            amount REAL NOT NULL,
            category TEXT NOT NULL,
            date TEXT NOT NULL
        )
    """)
    conn.commit()


def show_categories():
    print("\nCategories:")
    for i, category in enumerate(CATEGORIES, start=1):
        print(f"{i}. {category}")


def get_category():
    while True:
        show_categories()
        choice = input("Choose category: ").strip()

        try:
            choice = int(choice)

            if 1 <= choice <= len(CATEGORIES):
                return CATEGORIES[choice - 1]

            print("Please choose a valid category.")

        except ValueError:
            print("Please enter a number.")


def get_amount():
    while True:
        try:
            amount = float(input("Enter amount: "))

            if amount > 0:
                return amount

            print("Amount must be greater than 0.")

        except ValueError:
            print("Please enter a valid amount.")


def get_date():
    while True:
        date = input("Enter date (YYYY-MM-DD): ").strip()

        try:
            datetime.strptime(date, "%Y-%m-%d")
            return date

        except ValueError:
            print("Invalid date format. Use YYYY-MM-DD.")


def add_expense(conn):
    print("\n--- Add Expense ---")

    while True:
        description = input("Enter description: ").strip()

        if description:
            break

        print("Description cannot be empty.")

    amount = get_amount()
    category = get_category()
    date = get_date()

    conn.execute("""
        INSERT INTO expenses (description, amount, category, date)
        VALUES (?, ?, ?, ?)
    """, (description, amount, category, date))

    conn.commit()
    print("Expense added successfully.")


def print_expenses(expenses):
    if not expenses:
        print("\nNo expenses found.")
        return

    print("\n" + "-" * 75)
    print(
        f"{'ID':<5}"
        f"{'Description':<25}"
        f"{'Amount':<12}"
        f"{'Category':<18}"
        f"{'Date':<12}"
    )
    print("-" * 75)

    for expense in expenses:
        expense_id, description, amount, category, date = expense

        print(
            f"{expense_id:<5}"
            f"{description[:23]:<25}"
            f"{amount:<12.2f}"
            f"{category:<18}"
            f"{date:<12}"
        )

    print("-" * 75)


def view_expenses(conn):
    cursor = conn.execute("""
        SELECT id, description, amount, category, date
        FROM expenses
        ORDER BY date DESC
    """)

    expenses = cursor.fetchall()
    print_expenses(expenses)


def delete_expense(conn):
    print("\n--- Delete Expense ---")

    try:
        expense_id = int(input("Enter expense ID: "))

        cursor = conn.execute(
            "SELECT * FROM expenses WHERE id = ?",
            (expense_id,)
        )

        expense = cursor.fetchone()

        if expense is None:
            print("Expense ID not found.")
            return

        conn.execute(
            "DELETE FROM expenses WHERE id = ?",
            (expense_id,)
        )

        conn.commit()
        print("Expense deleted successfully.")

    except ValueError:
        print("Please enter a valid ID.")


def filter_by_category(conn):
    print("\n--- Filter by Category ---")

    category = get_category()

    cursor = conn.execute("""
        SELECT id, description, amount, category, date
        FROM expenses
        WHERE category = ?
        ORDER BY date DESC
    """, (category,))

    expenses = cursor.fetchall()
    print_expenses(expenses)


def total_spending(conn):
    cursor = conn.execute(
        "SELECT SUM(amount) FROM expenses"
    )

    total = cursor.fetchone()[0]

    if total is None:
        total = 0

    print(f"\nTotal Spending: Rs. {total:.2f}")


def category_summary(conn):
    cursor = conn.execute("""
        SELECT category, SUM(amount)
        FROM expenses
        GROUP BY category
        ORDER BY SUM(amount) DESC
    """)

    summary = cursor.fetchall()

    if not summary:
        print("\nNo expenses found.")
        return

    print("\n--- Category-wise Summary ---")
    print("-" * 35)
    print(f"{'Category':<20}{'Amount':>15}")
    print("-" * 35)

    for category, amount in summary:
        print(f"{category:<20}Rs. {amount:>11.2f}")

    print("-" * 35)


def monthly_summary(conn):
    cursor = conn.execute("""
        SELECT strftime('%Y-%m', date), SUM(amount)
        FROM expenses
        GROUP BY strftime('%Y-%m', date)
        ORDER BY strftime('%Y-%m', date) DESC
    """)

    summary = cursor.fetchall()

    if not summary:
        print("\nNo expenses found.")
        return

    print("\n--- Monthly Summary ---")
    print("-" * 30)
    print(f"{'Month':<15}{'Amount':>15}")
    print("-" * 30)

    for month, amount in summary:
        print(f"{month:<15}Rs. {amount:>11.2f}")

    print("-" * 30)


def show_menu():
    print("\n" + "=" * 40)
    print("      PERSONAL EXPENSE TRACKER")
    print("=" * 40)
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. Delete Expense")
    print("4. Filter by Category")
    print("5. Total Spending")
    print("6. Category-wise Summary")
    print("7. Monthly Summary")
    print("8. Exit")
    print("=" * 40)


def main():
    conn = connect_db()
    create_table(conn)

    try:
        while True:
            show_menu()
            choice = input("Enter your choice: ").strip()

            if choice == "1":
                add_expense(conn)

            elif choice == "2":
                view_expenses(conn)

            elif choice == "3":
                delete_expense(conn)

            elif choice == "4":
                filter_by_category(conn)

            elif choice == "5":
                total_spending(conn)

            elif choice == "6":
                category_summary(conn)

            elif choice == "7":
                monthly_summary(conn)

            elif choice == "8":
                print("\nExiting Expense Tracker...")
                break

            else:
                print("Invalid choice. Please enter 1 to 8.")

    except KeyboardInterrupt:
        print("\n\nProgram stopped.")

    finally:
        conn.close()


if __name__ == "__main__":
    main()
