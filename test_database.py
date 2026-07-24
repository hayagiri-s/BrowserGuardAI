import sqlite3

database = r"temp/Chrome_History_20260721_120716.db"

conn = sqlite3.connect(database)

cursor = conn.cursor()

# Show all tables
cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")

tables = cursor.fetchall()

print("\nTables:\n")

for table in tables:
    print(table[0])

conn.close()