
import sqlite3

conn = sqlite3.connect("database/physiotherapy.db")
conn.row_factory = sqlite3.Row

cursor = conn.cursor()

sessions = cursor.execute("""
    SELECT *
    FROM sessions
    WHERE patient_id IN (14, 15)
""").fetchall()

for session in sessions:
    print(dict(session))

conn.close()
