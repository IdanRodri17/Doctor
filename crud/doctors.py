from db import get_session
from models import Doctor, Department, DoctorSchedule
from utils import get_valid_int, get_non_empty, print_table, get_optional_int


def create_doctor():
    """Create a new doctor"""
    print("\n── Create New Doctor ──")
    first_name = get_non_empty("  First Name: ")
    last_name = get_non_empty("  Last Name: ")
    email = get_non_empty("  Email: ")
    specialization = get_non_empty("  Specialization: ")
    years = get_valid_int("  Years of Experience: ", min_val=0, max_val=60)
    licence_number = get_non_empty("  License Number: ")

    with get_session() as session:
        depts = session.query(Department).all()
        if not depts:
            print("No departments available. Please add departments first.")
            return
        print("\n  Available Departments:")
        for dept in depts:
            print(f"  {dept.id}. {dept.name}")

        dept_id = get_valid_int("  Department ID: ", min_val=1)
        dept = session.get(Department, dept_id)
        if not dept:
            print(f"  ⚠ No department found with ID {dept_id}")
            return

        doctor = Doctor(
            first_name=first_name,
            last_name=last_name,
            email=email,
            specialization=specialization,
        )
        session.add(doctor)
    print(f"Doctor {first_name} {last_name} created successfully!")


def list_doctors():
    """List all doctors"""
    print("\n── All Doctors ──")
    with get_session() as session:
        doctors = (
            session.query(Doctor, Department.name)
            .join(Department)
            .order_by(Department.name, Doctor.last_name)
            .all()
        )

        rows = [
            (
                d.id,
                f"Dr. {d.first_name} {d.last_name}",
                dept_name,
                d.specialization,
                f"{d.years_experience} yrs",
            )
            for d, dept_name in doctors
        ]

    print_table(["ID", "Doctor", "Department", "Specialization", "Experience"], rows)


def get_doctor_by_id():
    """Get a doctor by ID"""
    doctor_id = get_valid_int("  Doctor ID: ", min_val=1)
    with get_session() as session:
        doctor = session.get(Doctor, doctor_id)
        if not doctor:
            print(f"  ⚠ No doctor found with ID {doctor_id}")
            return
        print(f"\n  Doctor #{doctor.id}")
        print(f"  Name:           Dr. {doctor.first_name} {doctor.last_name}")
        print(f"  Email:          {doctor.email}")
        print(f"  Specialization:  {doctor.specialization}")
        print(f"  Experience:      {doctor.years_experience} years")
        print(
            f"  Department:      {doctor.department.name if doctor.department else '—'}"
        )

        if doctor.schedule:
            s = doctor.schedule
            print("\n  Schedule:")
            print(f" Days: {s.available_days}")
            print(f" Shift: {s.shift}")
            print(f" Max Patients: {s.max_patients_per_day}/day")
            print(f" Office: {s.office_number or '—'}")
            print(f" Walk-ins: {'Yes' if s.accepts_walk_ins else 'No'}")
        else:
            print("\n  No schedule assigned.")

        print(f" Appointments: {len(doctor.appointments)}")


def update_doctor():
    """Update an existing doctor"""
    doctor_id = get_valid_int("  Doctor ID to update: ", min_val=1)
    with get_session() as session:
        doctor = session.get(Doctor, doctor_id)
        if not doctor:
            print(f"  ⚠ No doctor found with ID {doctor_id}")
            return

        print(f"  Current: Dr. {doctor.first_name} {doctor.last_name}")
        print(f"  Department: {doctor.department.name}")
        print("  (Press Enter to keep current value)\n")

        email = input(f"  Email [{doctor.email}]: ").strip()

        spec = input(f"  Specialization [{doctor.specialization}]: ").strip()

        years = get_optional_int(
            f"  Years [{doctor.years_experience}]: ", min_val=0, max_val=50
        )
        if years is not None:
            doctor.years_experience = years

        if email:
            doctor.email = email
        if spec:
            doctor.specialization = spec
        if years:
            doctor.years_experience = int(years)

    print(f"Doctor #{doctor.id} updated successfully!")


def delete_doctor():
    """Delete a doctor by ID"""
    doctor_id = get_valid_int("  Doctor ID to delete: ", min_val=1)
    with get_session() as session:
        doctor = session.get(Doctor, doctor_id)
        if not doctor:
            print(f"  ⚠ No doctor found with ID {doctor_id}")
            return

        if doctor.appointments:
            print(f"  ⚠ Cannot delete — Dr. {doctor.first_name} {doctor.last_name}")
            print(f"    has {len(doctor.appointments)} appointments")
            return

        if doctor.schedule:
            session.delete(doctor.schedule)

        confirm = (
            input(f"  Delete Dr. {doctor.first_name} {doctor.last_name}? (y/N): ")
            .strip()
            .lower()
        )
        if confirm == "y":
            session.delete(doctor)
            print(f"Doctor #{doctor.id} deleted successfully!")

            print("  ✅ Doctor deleted!")
        else:
            print("  ❌ Cancelled.")


def assign_schedule():
    """Assign doctor schedule"""
    doctor_id = get_valid_int("  Doctor ID to assign schedule: ", min_val=1)
    with get_session() as session:
        doctor = session.get(Doctor, doctor_id)
        if not doctor:
            print(f"  ⚠ No doctor found with ID {doctor_id}")
            return

        if doctor.schedule:
            print(
                f"  ⚠ Dr. {doctor.first_name} {doctor.last_name} already has a schedule."
            )
            print(
                f"    Shift: {doctor.schedule.shift}, Days: {doctor.schedule.available_days}"
            )
            overwrite = input("  Overwrite? (y/N): ").strip().lower()
            if overwrite != "y":
                return
            session.delete(doctor.schedule)
            session.flush()

        print(f"  Assigning schedule for Dr. {doctor.first_name} {doctor.last_name}")
        days = get_non_empty("  Available Days (e.g. Sun/Mon/Tue): ")
        print("  Shift options: morning / evening / night")
        shift = get_non_empty("  Shift: ").lower()
        while shift not in ("morning", "evening", "night"):
            print("  ⚠ Invalid shift. Please enter Morning, Afternoon, or Evening.")
            shift = get_non_empty("  Shift: ").lower()

        max_patients = get_valid_int("  Max Patients Per Day: ", min_val=1, max_val=50)
        office = input("  Office number (or Enter to skip): ").strip() or None
        walk_ins = input("  Accept walk-ins? (y/N): ").strip().lower() == "y"

        schedule = DoctorSchedule(
            doctor_id=doctor.id,
            available_days=days,
            shift=shift,
            max_patients_per_day=max_patients,
            office_number=office,
            accepts_walk_ins=walk_ins,
        )

        session.add(schedule)
        print(f"  ✅ Schedule assigned to Dr. {doctor.first_name} {doctor.last_name}!")
