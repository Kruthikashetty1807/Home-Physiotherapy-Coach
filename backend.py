
import database


# ---------------- INITIALIZATION ----------------

def initialize_backend():

    database.create_tables()

    print("Backend initialized successfully!")


# ---------------- AUTHENTICATION ----------------

def register_physiotherapist(name, email, password):

    return database.register_physiotherapist(
        name, email, password
    )


def register_patient_account(
    name, email, password, age, gender
):

    return database.register_patient_account(
        name, email, password, age, gender
    )


def login_user(email, password):

    return database.login_user(email, password)


def fetch_patient_by_user_id(user_id):

    return database.get_patient_by_user_id(user_id)


# ---------------- PATIENT MANAGEMENT ----------------

def register_patient(
    name, age, gender, physiotherapist_id=None
):

    return database.add_patient(
        name,
        age,
        gender,
        physiotherapist_id
    )


def fetch_patients(physiotherapist_id=None):

    if physiotherapist_id is None:
        return database.get_patients()

    return database.get_patients_by_physiotherapist(
        physiotherapist_id
    )


# ---------------- EXISTING PATIENT ACCOUNT LINKING ----------------

def fetch_available_patient_accounts(physiotherapist_id):

    return database.get_available_patient_accounts(
        physiotherapist_id
    )


def link_existing_patient(
    patient_user_id, physiotherapist_id
):

    return database.link_patient_to_physiotherapist(
        patient_user_id,
        physiotherapist_id
    )


# ---------------- PRESCRIPTIONS ----------------

def create_prescription(
    patient_id,
    exercise,
    target_reps,
    instructions,
    created_by=None,
    min_angle=None,
    max_angle=None,
    sets=1
):

    return database.add_prescription(
        patient_id,
        exercise,
        target_reps,
        instructions,
        created_by,
        min_angle,
        max_angle,
        sets
    )
def fetch_active_prescriptions_by_physiotherapist(physiotherapist_id):
    return database.get_active_prescriptions_by_physiotherapist(
        physiotherapist_id
    )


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
    return database.update_prescription(
        prescription_id,
        physiotherapist_id,
        exercise,
        sets,
        target_reps,
        instructions,
        min_angle,
        max_angle
    )

def fetch_active_prescription(patient_id):

    return database.get_active_prescription(patient_id)


def fetch_prescriptions(patient_id):

    return database.get_prescriptions(patient_id)


def fetch_active_prescriptions(patient_id):

    return database.get_active_prescriptions(patient_id)


# ---------------- EXERCISE SESSIONS ----------------

def complete_session(
    patient_id,
    prescription_id,
    exercise,
    completed_reps,
    target_reps,
    duration_seconds
):

    return database.save_session(
        patient_id,
        prescription_id,
        exercise,
        completed_reps,
        target_reps,
        duration_seconds
    )


def fetch_session_history(patient_id):

    return database.get_sessions(patient_id)


# ---------------- MAIN ----------------

if __name__ == "__main__":

    initialize_backend()
