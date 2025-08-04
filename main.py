
import psycopg2
import psycopg2.extras


# Connect to PostgreSQL
conn = psycopg2.connect(
    dbname='postgres',
    user='postgres',
    password='admin',
    host='localhost',
    port='5432',
    cursor_factory=psycopg2.extras.RealDictCursor
)

########################### with
# try:
#     cursor.execute("""
#         CREATE TABLE bank_account (
#             id SERIAL PRIMARY KEY,
#             name TEXT NOT NULL,
#             balance NUMERIC CHECK (balance >= 0)
#         )
#     """)
# finally:
#     conn.close()
#
# with conn:
#     cursor.execute("""
#         CREATE TABLE bank_account (
#             id SERIAL PRIMARY KEY,
#             name TEXT NOT NULL,
#             balance NUMERIC CHECK (balance >= 0)
#         )
#     """)

cursor = conn.cursor()

def create_table():
    # 1. Create table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS bank_account (
            id SERIAL PRIMARY KEY,
            name TEXT NOT NULL,
            balance NUMERIC CHECK (balance >= 0)
        )
    """)

def insert_new_account():
    # 2. Clean and insert initial data
    cursor.execute("DELETE FROM bank_account")
    cursor.execute("INSERT INTO bank_account (name, balance) VALUES (%s, %s)", ("Alice", 1000))
    cursor.execute("INSERT INTO bank_account (name, balance) VALUES (%s, %s)", ("Bob", 100))
    print("Initial data inserted.\n")

create_table()
# insert_new_account()

# TRX
# print("Starting transaction to transfer money...")
try:
    cursor.execute("UPDATE bank_account SET balance = balance + 200 WHERE id = 1")
    cursor.execute("UPDATE bank_account SET balance = balance - 200 WHERE id = 2")
    conn.commit()  # commits the trx
except Exception as e:
    conn.rollback()  # cancels the trx
    print("❌ Transaction failed. All changes rolled back.")
    print("Error:", e)

cursor.execute("SELECT id, name, balance FROM bank_account ORDER BY id")
rows = cursor.fetchall()
print("\nFinal state of bank_account:")
for row in rows:
    print(row)


conn.close()