
import sqlite3

conn = sqlite3.connect("database/physiotherapy.db")
cursor = conn.cursor()

print("\n--- PHYSIOTHERAPISTS ---")
cursor.execute("""
    SELECT id, full_name, email, role
    FROM users
""")
for row in cursor.fetchall():
    print(row)

print("\n--- PATIENTS ---")
cursor.execute("""
    SELECT id, name, user_id, physiotherapist_id
    FROM patients
""")
for row in cursor.fetchall():
    print(row)

print("\n--- PRESCRIPTIONS ---")
cursor.execute("""
    SELECT id, patient_id, exercise, created_by, active
    FROM prescriptions
""")
for row in cursor.fetchall():
    print(row)

print("\n--- SESSIONS ---")
cursor.execute("""
    SELECT id, patient_id, exercise, completed_reps
    FROM sessions
""")
for row in cursor.fetchall():
    print(row)

conn.close()
