
import sqlite3
import shutil

DB_PATH = "database/physiotherapy.db"

# Create backup
shutil.copy2(
    DB_PATH,
    "database/physiotherapy_before_link_fix.db"
)

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

try:
    # Remove login link from duplicate patient record
    cursor.execute("""
        UPDATE patients
        SET user_id = NULL
        WHERE id = 15
    """)

    # Link Pravalika's account to the patient
    # record that already has the prescription
    cursor.execute("""
        UPDATE patients
        SET user_id = 4
        WHERE id = 14
    """)

    conn.commit()
    print("Patient account linked successfully!")

except Exception as e:
    conn.rollback()
    print("Error:", e)

finally:
    conn.close()
