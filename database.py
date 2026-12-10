
import sqlite3


# Create database table
def create_table():
    conn = sqlite3.connect("expenses.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT NOT NULL,
            type TEXT NOT NULL,
            category TEXT NOT NULL,
            amount REAL NOT NULL,
            description TEXT
        )
    """)

    conn.commit()
    conn.close()


# Add transaction
def add_transaction(date, type, category, amount, description):
    conn = sqlite3.connect("expenses.db")
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO transactions
        (date, type, category, amount, description)
        VALUES (?, ?, ?, ?, ?)
    """, (date, type, category, amount, description))

    conn.commit()
    conn.close()


# View all transactions
def view_transactions():
    conn = sqlite3.connect("expenses.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM transactions")
    data = cursor.fetchall()

    conn.close()
    return data


# Update transaction
def update_transaction(id, date, type, category, amount, description):
    conn = sqlite3.connect("expenses.db")
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE transactions
        SET date=?, type=?, category=?, amount=?, description=?
        WHERE id=?
    """, (date, type, category, amount, description, id))

    conn.commit()
    conn.close()


# Delete transaction
def delete_transaction(id):
    conn = sqlite3.connect("expenses.db")
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM transactions WHERE id=?", (id,)
    )

    conn.commit()
    conn.close()


if __name__ == "__main__":
    create_table()
    print("Database is ready!")
