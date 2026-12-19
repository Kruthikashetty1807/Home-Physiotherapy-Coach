
import backend

# 1. Register a temporary test patient
patient_id = backend.register_patient(
    "Backend Test Patient",
    25,
    "Other"
)

print("Patient registered:", patient_id)

# 2. Create a test prescription
prescription_id = backend.create_prescription(
    patient_id,
    "Squats",
    5,
    "Testing database functionality"
)

print("Prescription created:", prescription_id)

# 3. Save a sample exercise session
backend.complete_session(
    patient_id,
    prescription_id,
    "Squats",
    3,
    5,
    60
)

print("Session saved successfully!")

# 4. Retrieve session history
sessions = backend.fetch_session_history(patient_id)

print("\nSession History:")
for session in sessions:
    print(session)
