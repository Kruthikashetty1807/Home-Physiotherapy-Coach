
import sqlite3
import os
import hashlib
import secrets
import hmac
import re


BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DB_PATH = os.path.join(
    BASE_DIR, "database", "physiotherapy.db"
)


# ---------------- DATABASE CONNECTION ----------------

def get_connection():

    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)

    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")

    return conn


# ---------------- PASSWORD SECURITY ----------------

def hash_password(password):

    salt = secrets.token_bytes(16)

    password_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt,
        600000
    )

    return salt.hex() + "$" + password_hash.hex()


def verify_password(password, stored_hash):

    try:

        salt_hex, hash_hex = stored_hash.split("$")
        salt = bytes.fromhex(salt_hex)

        new_hash = hashlib.pbkdf2_hmac(
            "sha256",
            password.encode("utf-8"),
            salt,
            600000
        )

        return hmac.compare_digest(
            new_hash.hex(),
            hash_hex
        )

    except (ValueError, TypeError):
        return False


# ---------------- DATABASE INITIALIZATION ----------------

def create_tables():

    conn = get_connection()
    cursor = conn.cursor()

    try:

        # USERS TABLE
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                full_name TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL,
                role TEXT NOT NULL
            )
        """)

        # PATIENTS TABLE
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS patients (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                age INTEGER,
                gender TEXT,
                user_id INTEGER UNIQUE,
                physiotherapist_id INTEGER,
                FOREIGN KEY(user_id) REFERENCES users(id),
                FOREIGN KEY(physiotherapist_id) REFERENCES users(id)
            )
        """)

        # PRESCRIPTIONS TABLE
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS prescriptions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                patient_id INTEGER NOT NULL,
                exercise TEXT NOT NULL,
                target_reps INTEGER,
                sets INTEGER DEFAULT 1,
                instructions TEXT,
                min_angle REAL,
                max_angle REAL,
                prescribed_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                active INTEGER DEFAULT 1,
                created_by INTEGER,
                FOREIGN KEY(patient_id) REFERENCES patients(id),
                FOREIGN KEY(created_by) REFERENCES users(id)
            )
        """)

        # SESSIONS TABLE
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS sessions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                patient_id INTEGER NOT NULL,
                prescription_id INTEGER,
                exercise TEXT NOT NULL,
                completed_reps INTEGER DEFAULT 0,
                target_reps INTEGER,
                duration_seconds INTEGER,
                session_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY(patient_id) REFERENCES patients(id),
                FOREIGN KEY(prescription_id) REFERENCES prescriptions(id)
            )
        """)

        # ---------------- SAFE MIGRATIONS ----------------

        patient_columns = {
            row["name"]
            for row in cursor.execute(
                "PRAGMA table_info(patients)"
            ).fetchall()
        }

        if "user_id" not in patient_columns:

            cursor.execute("""
                ALTER TABLE patients
                ADD COLUMN user_id INTEGER
                REFERENCES users(id)
            """)

        if "physiotherapist_id" not in patient_columns:

            cursor.execute("""
                ALTER TABLE patients
                ADD COLUMN physiotherapist_id INTEGER
                REFERENCES users(id)
            """)

        prescription_columns = {
            row["name"]
            for row in cursor.execute(
                "PRAGMA table_info(prescriptions)"
            ).fetchall()
        }

        if "created_by" not in prescription_columns:

            cursor.execute("""
                ALTER TABLE prescriptions
                ADD COLUMN created_by INTEGER
                REFERENCES users(id)
            """)

        if "min_angle" not in prescription_columns:

            cursor.execute("""
                ALTER TABLE prescriptions
                ADD COLUMN min_angle REAL
            """)

        if "max_angle" not in prescription_columns:

            cursor.execute("""
                ALTER TABLE prescriptions
                ADD COLUMN max_angle REAL
            """)

        # ADD SETS COLUMN TO EXISTING DATABASE
        if "sets" not in prescription_columns:

            cursor.execute("""
                ALTER TABLE prescriptions
                ADD COLUMN sets INTEGER DEFAULT 1
            """)

        # INDEXES
        cursor.execute("""
            CREATE INDEX IF NOT EXISTS
            idx_patients_physiotherapist
            ON patients(physiotherapist_id)
        """)

        cursor.execute("""
            CREATE INDEX IF NOT EXISTS
            idx_prescriptions_patient
            ON prescriptions(patient_id)
        """)

        cursor.execute("""
            CREATE INDEX IF NOT EXISTS
            idx_sessions_patient
            ON sessions(patient_id)
        """)

        # SAMPLE PATIENTS ONLY IF TABLE IS EMPTY
        cursor.execute("SELECT COUNT(*) FROM patients")

        if cursor.fetchone()[0] == 0:

            sample_patients = [
                ("Patient One", 25, "Other"),
                ("Patient Two", 30, "Other"),
                ("Patient Three", 35, "Other"),
                ("Patient Four", 40, "Other")
            ]

            cursor.executemany("""
                INSERT INTO patients (name, age, gender)
                VALUES (?, ?, ?)
            """, sample_patients)

        conn.commit()

    except Exception:

        conn.rollback()
        raise

    finally:
        conn.close()


# ---------------- AUTHENTICATION ----------------

def register_physiotherapist(name, email, password):

    name = name.strip()
    email = email.strip().lower()

    if not name or not email or not password:
        raise ValueError("All fields are required.")

    if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
        raise ValueError("Enter a valid email address.")

    if len(password) < 8:
        raise ValueError(
            "Password must contain at least 8 characters."
        )

    conn = get_connection()

    try:

        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO users
            (full_name, email, password_hash, role)
            VALUES (?, ?, ?, 'physiotherapist')
        """, (
            name,
            email,
            hash_password(password)
        ))

        user_id = cursor.lastrowid

        conn.commit()

        return user_id

    except sqlite3.IntegrityError:

        raise ValueError(
            "An account with this email already exists."
        )

    finally:
        conn.close()



def register_patient_account(
    name, email, password, age, gender
):

    name = name.strip()
    email = email.strip().lower()

    if not name or not email or not password:
        raise ValueError("All fields are required.")

    if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
        raise ValueError("Enter a valid email address.")

    if len(password) < 8:
        raise ValueError(
            "Password must contain at least 8 characters."
        )

    if not 1 <= int(age) <= 120:
        raise ValueError("Enter a valid age.")

    conn = get_connection()

    try:
        cursor = conn.cursor()

        # Create the login account
        cursor.execute("""
            INSERT INTO users
            (full_name, email, password_hash, role)
            VALUES (?, ?, ?, 'patient')
        """, (
            name,
            email,
            hash_password(password)
        ))

        user_id = cursor.lastrowid

        # Find matching patient profiles without login accounts
        cursor.execute("""
            SELECT id
            FROM patients
            WHERE user_id IS NULL
            AND LOWER(TRIM(name)) = LOWER(TRIM(?))
            AND age = ?
            AND LOWER(TRIM(gender)) = LOWER(TRIM(?))
        """, (
            name,
            int(age),
            gender.strip()
        ))

        matching_patients = cursor.fetchall()

        if len(matching_patients) > 1:
            raise ValueError(
                "Multiple patient profiles match these details. "
                "Please ask your physiotherapist to link your account."
            )

        if len(matching_patients) == 1:

            # Link the existing patient profile
            patient_id = matching_patients[0]["id"]

            cursor.execute("""
                UPDATE patients
                SET user_id = ?
                WHERE id = ?
            """, (
                user_id,
                patient_id
            ))

        else:

            # No existing profile: create a new one
            cursor.execute("""
                INSERT INTO patients
                (name, age, gender, user_id)
                VALUES (?, ?, ?, ?)
            """, (
                name,
                int(age),
                gender,
                user_id
            ))

            patient_id = cursor.lastrowid

        conn.commit()

        return patient_id

    except Exception:
        conn.rollback()
        raise

    finally:
        conn.close()


def login_user(email, password):

    email = email.strip().lower()

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, full_name, email, password_hash, role
        FROM users
        WHERE email = ?
    """, (email,))

    user = cursor.fetchone()

    conn.close()

    if user and verify_password(
        password,
        user["password_hash"]
    ):

        return {
            "id": user["id"],
            "name": user["full_name"],
            "email": user["email"],
            "role": user["role"]
        }

    return None


def get_patient_by_user_id(user_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM patients
        WHERE user_id = ?
    """, (user_id,))

    patient = cursor.fetchone()

    conn.close()

    return dict(patient) if patient else None


# ---------------- PATIENT MANAGEMENT ----------------

def add_patient(
    name,
    age,
    gender,
    physiotherapist_id=None
):

    conn = get_connection()

    try:

        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO patients (
                name,
                age,
                gender,
                physiotherapist_id
            )
            VALUES (?, ?, ?, ?)
        """, (
            name,
            age,
            gender,
            physiotherapist_id
        ))

        patient_id = cursor.lastrowid

        conn.commit()

        return patient_id

    except Exception:

        conn.rollback()
        raise

    finally:
        conn.close()


def get_patients():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM patients
        ORDER BY id
    """)

    patients = [
        dict(row)
        for row in cursor.fetchall()
    ]

    conn.close()

    return patients


def get_patients_by_physiotherapist(physiotherapist_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM patients
        WHERE physiotherapist_id = ?
        ORDER BY id
    """, (physiotherapist_id,))

    patients = [
        dict(row)
        for row in cursor.fetchall()
    ]

    conn.close()

    return patients


# ---------------- EXISTING PATIENT ACCOUNT LINKING ----------------

def get_available_patient_accounts(physiotherapist_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            p.id AS patient_id,
            p.name,
            p.age,
            p.gender,
            p.user_id,
            u.email,
            p.physiotherapist_id
        FROM patients p
        JOIN users u ON p.user_id = u.id
        WHERE u.role = 'patient'
          AND (
              p.physiotherapist_id IS NULL
              OR p.physiotherapist_id = ?
          )
        ORDER BY p.name
    """, (physiotherapist_id,))

    patients = [
        dict(row)
        for row in cursor.fetchall()
    ]

    conn.close()

    return patients


def link_patient_to_physiotherapist(
    patient_user_id,
    physiotherapist_id
):

    conn = get_connection()

    try:

        cursor = conn.cursor()

        cursor.execute("""
            SELECT id
            FROM users
            WHERE id = ?
              AND role = 'physiotherapist'
        """, (physiotherapist_id,))

        if not cursor.fetchone():
            raise ValueError(
                "Invalid physiotherapist account."
            )

        cursor.execute("""
            SELECT id, physiotherapist_id
            FROM patients
            WHERE user_id = ?
        """, (patient_user_id,))

        patient = cursor.fetchone()

        if not patient:
            raise ValueError(
                "Patient account not found."
            )

        if (
            patient["physiotherapist_id"] is not None
            and patient["physiotherapist_id"] != physiotherapist_id
        ):
            raise ValueError(
                "This patient is already linked to another physiotherapist."
            )

        cursor.execute("""
            UPDATE patients
            SET physiotherapist_id = ?
            WHERE user_id = ?
        """, (
            physiotherapist_id,
            patient_user_id
        ))

        conn.commit()

        return patient["id"]

    except Exception:

        conn.rollback()
        raise

    finally:
        conn.close()


# ---------------- PRESCRIPTIONS ----------------

def add_prescription(
    patient_id,
    exercise,
    target_reps,
    instructions,
    created_by=None,
    min_angle=None,
    max_angle=None,
    sets=1
):

    if int(sets) < 1:
        raise ValueError("Sets must be at least 1.")

    if int(target_reps) < 1:
        raise ValueError("Repetitions must be at least 1.")

    conn = get_connection()

    try:

        cursor = conn.cursor()

        # VERIFY PATIENT OWNERSHIP
        if created_by is not None:

            cursor.execute("""
                SELECT id
                FROM patients
                WHERE id = ?
                  AND physiotherapist_id = ?
            """, (
                patient_id,
                created_by
            ))

            if not cursor.fetchone():
                raise ValueError(
                    "This patient is not linked to this physiotherapist."
                )

        # INSERT PRESCRIPTION WITH SETS
        cursor.execute("""
            INSERT INTO prescriptions (
                patient_id,
                exercise,
                target_reps,
                sets,
                instructions,
                created_by,
                min_angle,
                max_angle,
                active
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, 1)
        """, (
            patient_id,
            exercise,
            int(target_reps),
            int(sets),
            instructions,
            created_by,
            min_angle,
            max_angle
        ))

        prescription_id = cursor.lastrowid

        conn.commit()

        return prescription_id

    except Exception:

        conn.rollback()
        raise

    finally:
        conn.close()


def get_prescriptions(patient_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM prescriptions
        WHERE patient_id = ?
        ORDER BY prescribed_date DESC
    """, (patient_id,))

    prescriptions = [
        dict(row)
        for row in cursor.fetchall()
    ]

    conn.close()

    return prescriptions


def get_active_prescriptions(patient_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM prescriptions
        WHERE patient_id = ?
          AND active = 1
        ORDER BY prescribed_date DESC
    """, (patient_id,))

    prescriptions = [
        dict(row)
        for row in cursor.fetchall()
    ]

    conn.close()

    return prescriptions


def get_active_prescription(patient_id):

    prescriptions = get_active_prescriptions(patient_id)

    return prescriptions[0] if prescriptions else None

def get_active_prescriptions_by_physiotherapist(physiotherapist_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT prescriptions.*, patients.name AS patient_name
        FROM prescriptions
        JOIN patients
        ON prescriptions.patient_id = patients.id
        WHERE prescriptions.active = 1
          AND patients.physiotherapist_id = ?
        ORDER BY prescriptions.prescribed_date DESC
    """, (physiotherapist_id,))

    prescriptions = [dict(row) for row in cursor.fetchall()]

    conn.close()

    return prescriptions


def update_prescription(
    prescription_id,
    physiotherapist_id,
    exercise,
    sets,
    target_reps,
    instructions,
    min_angle=None,
    max_angle=None
):

    conn = get_connection()

    try:
        cursor = conn.cursor()

        cursor.execute("""
            UPDATE prescriptions
            SET exercise = ?,
                sets = ?,
                target_reps = ?,
                instructions = ?,
                min_angle = ?,
                max_angle = ?
            WHERE id = ?
              AND active = 1
              AND patient_id IN (
                  SELECT id FROM patients
                  WHERE physiotherapist_id = ?
              )
        """, (
            exercise,
            int(sets),
            int(target_reps),
            instructions,
            min_angle,
            max_angle,
            prescription_id,
            physiotherapist_id
        ))

        if cursor.rowcount == 0:
            raise ValueError("Prescription not found or not authorized.")

        conn.commit()

    except Exception:
        conn.rollback()
        raise

    finally:
        conn.close()


# ---------------- EXERCISE SESSIONS ----------------

def save_session(
    patient_id,
    prescription_id,
    exercise,
    completed_reps,
    target_reps,
    duration_seconds
):

    conn = get_connection()

    try:

        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO sessions (
                patient_id,
                prescription_id,
                exercise,
                completed_reps,
                target_reps,
                duration_seconds
            )
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            patient_id,
            prescription_id,
            exercise,
            completed_reps,
            target_reps,
            duration_seconds
        ))

        session_id = cursor.lastrowid

        conn.commit()

        return session_id

    except Exception:

        conn.rollback()
        raise

    finally:
        conn.close()


def get_sessions(patient_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM sessions
        WHERE patient_id = ?
        ORDER BY session_date DESC
    """, (patient_id,))

    results = [
        dict(row)
        for row in cursor.fetchall()
    ]

    conn.close()

    return results


# ---------------- MAIN ----------------

if __name__ == "__main__":

    create_tables()

    print("Database initialized successfully!")
    print("Patients:", get_patients())
