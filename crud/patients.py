from datetime import date
from db import get_session
from models import Patient
from utils import get_valid_int, get_non_empty, print_table


def create_patient():
    """Create a new patient"""
    print("\n── Create New Patient ──")
    first_name = get_non_empty("  First Name: ")
    last_name = get_non_empty("  Last Name: ")
    id_number = get_non_empty("  ID Number: ")
    phone = get_non_empty("  Phone Number: ")

    while True:
        birth_str = input("  Birth Date (YYYY-MM-DD): ").strip()
        try:
            birth_date = date.fromisoformat(birth_str)
            break
        except ValueError:
            print("  ⚠ Invalid date format. Please use YYYY-MM-DD.")

    valid_blood = ["A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-"]
    blood = input(f" Blood type {valid_blood} (or Enter to skip): ").strip().upper()
    if blood and blood not in valid_blood:
        print(f"  ⚠ Invalid blood type. Skipping blood type.")
        blood = None
    blood = blood or None  # Convert empty string to None

    emergency = input("  Emergency contact (or Enter to skip): ").strip() or None

    with get_session() as session:
        patient = Patient(
            first_name=first_name,
            last_name=last_name,
            id_number=id_number,
            phone=phone,
            birth_date=birth_date,
            blood_type=blood,
            emergency_contact=emergency,
        )
        session.add(patient)
        print(f"Patient {first_name} {last_name} created successfully!")


def list_patients():
    """List all patients"""
    print("\n── All Patients ──")
    with get_session() as session:
        patients = session.query(Patient).order_by(Patient.last_name).all()
        rows = [
            (
                p.id,
                f"{p.first_name} {p.last_name}",
                p.id_number,
                p.phone,
                p.birth_date.strftime("%Y-%m-%d"),
                p.blood_type or "-",
            )
            for p in patients
        ]
    print_table(["ID", "Name", "ID Number", "Phone", "Birth Date", "Blood Type"], rows)


def get_patient_by_id():
    """Get a patient by ID"""
    patient_id = get_valid_int("  Enter Patient ID: ")
    with get_session() as session:
        patient = session.get(Patient, patient_id)
        if not patient:
            print(f"  ⚠ No patient found with ID {patient_id}")
            return

        print(f"\n  🧑 {patient.first_name} {patient.last_name}")
        print(f"  ID Number:     {patient.id_number}")
        print(f"  Birth Date:    {patient.birth_date}")
        print(f"  Phone:         {patient.phone}")
        print(f"  Blood Type:    {patient.blood_type or '—'}")
        print(f"  Emergency:     {patient.emergency_contact or '—'}")
        print(f"  Appointments:  {len(patient.appointments)}")


def update_patient():
    """Update an existing patient"""
    patient_id = get_valid_int("  Enter Patient ID to update: ")
    with get_session() as session:
        patient = session.get(Patient, patient_id)
        if not patient:
            print(f"  ⚠ No patient found with ID {patient_id}")
            return

        print(f"  Current: {patient.first_name} {patient.last_name}")
        print("  (Press Enter to keep current value)\n")

        phone = input(f"  Phone [{patient.phone}]: ").strip()
        emergency = input(
            f"  Emergency contact [{patient.emergency_contact or '—'}]: "
        ).strip()

        if phone:
            patient.phone = phone
        if emergency:
            patient.emergency_contact = emergency

    print("  ✅ Patient updated!")


def delete_patient():
    """Delete a patient by ID"""
    patient_id = get_valid_int("  Enter Patient ID to delete: ")
    with get_session() as session:
        patient = session.get(Patient, patient_id)
        if not patient:
            print(f"  ⚠ No patient found with ID {patient_id}")
            return

        if patient.appointments:
            print(f"  ⚠ Cannot delete — {patient.first_name} {patient.last_name}")
            print(f"    has {len(patient.appointments)} appointments")
            return

        confirm = (
            input(f"  Delete {patient.first_name} {patient.last_name}? (y/N): ")
            .strip()
            .lower()
        )
        if confirm == "y":
            session.delete(patient)
            print("  ✅ Patient deleted!")
        else:
            print("  ❌ Cancelled.")
