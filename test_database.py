
from database import (
    create_tables,
    add_patient,
    get_patients,
    add_prescription,
    get_prescriptions
)

create_tables()

# Add test patient
patient_id = add_patient(
    "Test Patient",
    25,
    "Female"
)

print("Patient ID:", patient_id)

# Display patients
print("Patients:", get_patients())

# Add prescription
prescription_id = add_prescription(
    patient_id,
    "Squats",
    10,
    "Perform slowly with proper support."
)

# Display prescriptions
print(
    "Prescriptions:",
    get_prescriptions(patient_id)
)
