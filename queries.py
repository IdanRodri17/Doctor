from models import Doctor, DoctorSchedule, Department, Patient, Appointment
from db import get_session
from utils import print_table, get_valid_int
from sqlalchemy import func, Integer


def q1_doctor_with_schedule():
    """Q1: Show each doctor with their schedule (JOIN 1:1)"""
    print("\n── Q1: Doctor Profiles + Schedules ──")
    with get_session() as session:
        results = (
            session.query(Doctor, DoctorSchedule)
            .join(DoctorSchedule, Doctor.id == DoctorSchedule.doctor_id)
            .all()
        )
        rows = [
            (
                f"Dr. {d.first_name} {d.last_name}",
                d.specialization,
                s.shift,
                s.available_days,
                s.office_number,
                "Yes" if s.accepts_walk_ins else "No",
            )
            for d, s in results
        ]
    print_table(
        ["Doctor", "Specialization", "Shift", "Days", "Office", "Walk-ins"], rows
    )


def q2_department_doctors():
    """Q2: List all doctors with their department (JOIN 1:N)"""
    print("\n── Q2:Department Staff List ──")
    with get_session() as session:
        results = (
            session.query(
                Department.name,
                Doctor.first_name,
                Doctor.last_name,
                Doctor.specialization,
                Doctor.years_experience,
            )
            .join(Doctor, Department.id == Doctor.department_id)
            .order_by(Department.name, Doctor.last_name)
            .all()
        )

        rows = [
            (dept, f"Dr. {fn} {ln}", spec, f"{ye} yrs")
            for dept, fn, ln, spec, ye in results
        ]
        print_table(
            ["Department", "Doctor", "Specialization", "Years of Experience"], rows
        )


def q3_patient_history():
    """Q3: Show patients with their appointment history (JOIN 1:N)"""
    print("\n── Q3: Patient Appointment History ──")
    patient_id = get_valid_int("  Enter Patient ID: ")
    with get_session() as session:
        patient = session.get(Patient, patient_id)
        if not patient:
            print(f"  ⚠ No patient found with ID {patient_id}")
            return
        print(f"\n  🧑 {patient.first_name} {patient.last_name}")
        print(f" blood type: {patient.blood_type or '—'}")

        results = (
            session.query(Appointment, Doctor)
            .join(Doctor, Appointment.doctor_id == Doctor.id)
            .filter(Appointment.patient_id == patient_id)
            .order_by(Appointment.appointment_date.desc())
            .all()
        )
        rows = [
            (
                str(a.appointment_date),
                a.time_slot,
                f"Dr. {d.first_name} {d.last_name}",
                a.diagnosis or "—",
                a.status,
                "Yes" if a.follow_up_needed else "No",
            )
            for a, d in results
        ]

        print_table(
            ["Date", "Time", "Doctor", "Diagnosis", "Status", "Follow-up"], rows
        )


def q4_busiest_doctors():
    """Top 5 doctors with completed appointments (JOIN + GROUP BY)"""
    print("\n── Q4: Busiest Doctors (Most Appointments) ──")
    with get_session() as session:
        results = (
            session.query(
                Doctor.first_name,
                Doctor.last_name,
                Department.name,
                func.count(Appointment.id).label("total_appointments"),
            )
            .join(Appointment, Doctor.id == Appointment.doctor_id)
            .join(Department, Doctor.department_id == Department.id)
            .filter(Appointment.status == "completed")
            .group_by(Doctor.id, Doctor.first_name, Doctor.last_name, Department.name)
            .order_by(func.count(Appointment.id).desc())
            .limit(5)
            .all()
        )
        rows = [(f"Dr. {fn} {ln}", dept, count) for fn, ln, dept, count in results]
        print_table(["Doctor", "Department", "Completed"], rows)


def q5_department_load():
    """Q5: Appointment count per department (JOIN + GROUP BY)"""
    print("\n── Q5: Department Load Analysis ──")
    with get_session() as session:
        results = (
            session.query(
                Department.name,
                func.count(Appointment.id).label("total"),
                func.sum(func.cast(Appointment.status == "completed", Integer)).label(
                    "completed"
                ),
                func.sum(func.cast(Appointment.status == "cancelled", Integer)).label(
                    "cancelled"
                ),
            )
            .join(Doctor, Department.id == Doctor.department_id)
            .join(Appointment, Doctor.id == Appointment.doctor_id)
            .group_by(Department.name)
            .order_by(func.count(Appointment.id).desc())
            .all()
        )
        rows = [
            (name, total, comp or 0, canc or 0) for name, total, comp, canc in results
        ]

    print_table(["Department", "Total", "Completed", "Cancelled"], rows)
