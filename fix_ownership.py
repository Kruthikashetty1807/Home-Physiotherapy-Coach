
import sqlite3
import shutil
import os

DB_PATH = os.path.join("database", "physiotherapy.db")
BACKUP_PATH = os.path.join(
    "database", "physiotherapy_before_ownership_fix.db"
)

PHYSIOTHERAPIST_ID = 1

# 1. Create a backup before changing anything
if not os.path.exists(BACKUP_PATH):
    shutil.copy2(DB_PATH, BACKUP_PATH)
    print("Database backup created.")
else:
    print("Existing backup found. Keeping it unchanged.")

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

try:
    # 2. Find patients whose prescriptions identify exactly one
    #    physiotherapist as their creator.
    cursor.execute("""
        SELECT
            patient_id,
            COUNT(DISTINCT created_by),
            MIN(created_by)
        FROM prescriptions
        WHERE created_by IS NOT NULL
        GROUP BY patient_id
        HAVING COUNT(DISTINCT created_by) = 1
    """)

    records = cursor.fetchall()
    updated = []

    # 3. Assign only unowned patients to their prescription's creator
    for patient_id, owner_count, owner_id in records:

        if owner_id != PHYSIOTHERAPIST_ID:
            continue

        cursor.execute("""
            UPDATE patients
            SET physiotherapist_id = ?
            WHERE id = ?
              AND physiotherapist_id IS NULL
        """, (PHYSIOTHERAPIST_ID, patient_id))

        if cursor.rowcount > 0:
            updated.append(patient_id)

    conn.commit()

    print("\nOwnership update completed.")
    print("Patients linked to Ram Gopal:", updated)

    # 4. Display the updated patient ownership
    cursor.execute("""
        SELECT id, name, user_id, physiotherapist_id
        FROM patients
        WHERE physiotherapist_id = ?
    """, (PHYSIOTHERAPIST_ID,))

    print("\nPatients assigned to Ram Gopal:")
    for row in cursor.fetchall():
        print(row)

except Exception as e:
    conn.rollback()
    print("Error:", e)

finally:
    conn.close()
