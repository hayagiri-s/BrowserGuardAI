import sqlite3

database = r"temp/Chrome_History_20260721_120716.db"

conn = sqlite3.connect(database)
cursor = conn.cursor()

cursor.execute("PRAGMA table_info(urls);")

columns = cursor.fetchall()

print("\nColumns in 'urls' table:\n")

for column in columns:
    print(column)

conn.close()