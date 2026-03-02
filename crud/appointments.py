from datetime import date
from db import get_session
from models import Appointment, Doctor, Patient
from utils import get_valid_int, get_non_empty, print_table


def create_appointment():
    """Create a new appointment"""
    print("\n── Create New Appointment ──")
    with get_session() as session:
        patients = session.query(Patient).order_by(Patient.last_name).all()
        if not patients:
            print("No patients available. Please add patients first.")
            return

        print("\n  Available Patients:")
        for p in patients:
            print(f"  {p.id}. {p.first_name} {p.last_name}")

        patient_id = get_valid_int("  Patient ID: ", min_val=1)
        patient = session.get(Patient, patient_id)
        if not patient:
            print(f"  ⚠ No patient found with ID {patient_id}")
            return

        doctors = session.query(Doctor).order_by(Doctor.last_name).all()
        print("\n  Available Doctors:")
        for d in doctors:
            print(f"  {d.id}. Dr. {d.first_name} {d.last_name} ({d.specialization})")

        doctor_id = get_valid_int("  Doctor ID: ", min_val=1)
        doctor = session.get(Doctor, doctor_id)
        if not doctor:
            print(f"  ⚠ No doctor found with ID {doctor_id}")
            return

        while True:
            date_str = input("  Appointment date (YYYY-MM-DD): ").strip()
            try:
                appt_date = date.fromisoformat(date_str)
                break
            except ValueError:
                print("  ⚠ Invalid date. Use YYYY-MM-DD")

        time_slot = input("  Time slot (e.g. 09:00, 14:30): ").strip()

        appointment = Appointment(
            patient_id=patient_id,
            doctor_id=doctor_id,
            appointment_date=appt_date,
            time_slot=time_slot,
            status="scheduled",
        )
        session.add(appointment)

        print(
            f"  ✅ Appointment created: {patient.first_name} with Dr. {doctor.last_name} on {appt_date}"
        )


def list_appointments():
    """List all appointments"""
    print("\n── All Appointments ──")
    with get_session() as session:
        results = (
            session.query(Appointment, Patient, Doctor)
            .join(Patient, Appointment.patient_id == Patient.id)
            .join(Doctor, Appointment.doctor_id == Doctor.id)
            .order_by(Appointment.appointment_date.desc())
            .all()
        )

        rows = [
            (
                a.id,
                f"{p.first_name} {p.last_name}",
                f"Dr. {d.first_name} {d.last_name}",
                a.appointment_date.strftime("%Y-%m-%d"),
                a.time_slot,
                a.status,
            )
            for a, p, d in results
        ]

        print_table(["ID", "Patient", "Doctor", "Date", "Time", "Status"], rows)


def get_appointment_by_id():
    appt_id = get_valid_int("\n  Enter appointment ID: ", min_val=1)
    with get_session() as session:
        appt = session.get(Appointment, appt_id)
        if not appt:
            print(f"  ⚠ Appointment #{appt_id} not found")
            return

        print(f"\n  📅 Appointment #{appt.id}")
        print(f"  Patient:    {appt.patient.first_name} {appt.patient.last_name}")
        print(f"  Doctor:     Dr. {appt.doctor.first_name} {appt.doctor.last_name}")
        print(f"  Department: {appt.doctor.department.name}")
        print(f"  Date:       {appt.appointment_date}")
        print(f"  Time:       {appt.time_slot}")
        print(f"  Status:     {appt.status}")
        print(f"  Diagnosis:  {appt.diagnosis or '—'}")
        print(f"  Prescription: {appt.prescription or '—'}")
        print(f"  Follow-up:  {'Yes' if appt.follow_up_needed else 'No'}")
        print(f"  Notes:      {appt.notes or '—'}")


def update_appointment():
    """Update an existing appointment"""
    appt_id = get_valid_int("\n  Enter appointment ID to update: ", min_val=1)
    with get_session() as session:
        appt = session.get(Appointment, appt_id)
        if not appt:
            print(f"  ⚠ Appointment #{appt_id} not found")
            return

        print(f"\n  📅 Appointment #{appt.id}")
        print(f"  Patient:    {appt.patient.first_name} {appt.patient.last_name}")
        print(f"  Doctor:     Dr. {appt.doctor.first_name} {appt.doctor.last_name}")
        print(f"  Department: {appt.doctor.department.name}")
        print(f" status:     {appt.status}")

        print("  (Press Enter to keep current value)\n")
        valid_statuses = ("scheduled", "completed", "cancelled", "no_show")
        print(f"  Status options: {', '.join(valid_statuses)}")
        status = input(f"  Status [{appt.status}]: ").strip().lower()
        if status:
            if status not in valid_statuses:
                print(f"  ⚠ Invalid status, keeping '{appt.status}'")
            else:
                appt.status = status
                print(f"  ✅ Status updated to '{status}'")

        diagnosis = input(f"  Diagnosis [{appt.diagnosis or '—'}]: ").strip()
        prescription = input(f"  Prescription [{appt.prescription or '—'}]: ").strip()
        notes = input(f"  Notes [{appt.notes or '—'}]: ").strip()
        follow = (
            input(
                f"  Follow-up needed (y/N) [{ 'y' if appt.follow_up_needed else 'N' }]: "
            )
            .strip()
            .lower()
        )

        if diagnosis:
            appt.diagnosis = diagnosis
        if prescription:
            appt.prescription = prescription
        if notes:
            appt.notes = notes
        if follow:
            appt.follow_up_needed = follow == "y"

        print("  ✅ Appointment updated successfully")


def delete_appointment():
    """Delete an appointment by ID"""
    appt_id = get_valid_int("\n  Enter appointment ID to delete: ", min_val=1)
    with get_session() as session:
        appt = session.get(Appointment, appt_id)
        if not appt:
            print(f"  ⚠ Appointment #{appt_id} not found")
            return

        if appt.status == "completed":
            print(
                "  ⚠ Cannot delete a completed appointment - medical records must be preserved"
            )
            return

        patient_name = f"{appt.patient.first_name} {appt.patient.last_name}"
        doctor_name = f"Dr. {appt.doctor.first_name} {appt.doctor.last_name}"
        confirm = (
            input(
                f"  Delete appointment for {patient_name} with {doctor_name} on {appt.appointment_date}? (y/N): "
            )
            .strip()
            .lower()
        )

        if confirm == "y":
            session.delete(appt)
            print("  ✅ Appointment deleted.")
        else:
            print("  ❌ Deletion cancelled.")
