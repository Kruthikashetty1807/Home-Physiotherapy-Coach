
import sqlite3

conn = sqlite3.connect("database/physiotherapy.db")
conn.row_factory = sqlite3.Row
cursor = conn.cursor()

print("\n--- PATIENT RECORDS ---")

patients = cursor.execute("""
    SELECT id, name, user_id
    FROM patients
""").fetchall()

for patient in patients:
    print(dict(patient))

print("\n--- PRESCRIPTIONS ---")

prescriptions = cursor.execute("""
    SELECT id, patient_id, exercise, target_reps, active
    FROM prescriptions
""").fetchall()

for prescription in prescriptions:
    print(dict(prescription))

conn.close()
