# routes/analytics.py — Business intelligence endpoints

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func, Integer
from models import Department, Doctor, Appointment
from dependencies import get_db

router = APIRouter(prefix="/analytics", tags=["Analytics"])


@router.get("/busiest-doctors")
def busiest_doctors(db: Session = Depends(get_db)):
    """Top 5 doctors by completed appointments."""
    results = (
        db.query(
            Doctor.first_name,
            Doctor.last_name,
            Department.name,
            func.count(Appointment.id).label("total"),
        )
        .join(Appointment)
        .join(Department)
        .filter(Appointment.status == "completed")
        .group_by(Doctor.id, Doctor.first_name, Doctor.last_name, Department.name)
        .order_by(func.count(Appointment.id).desc())
        .limit(5)
        .all()
    )
    return [
        {"doctor": f"Dr. {fn} {ln}", "department": d, "completed": t}
        for fn, ln, d, t in results
    ]


@router.get("/department-load")
def department_load(db: Session = Depends(get_db)):
    """Appointment breakdown per department."""
    results = (
        db.query(
            Department.name,
            func.count(Appointment.id).label("total"),
            func.sum(func.cast(Appointment.status == "completed", Integer)).label(
                "completed"
            ),
            func.sum(func.cast(Appointment.status == "cancelled", Integer)).label(
                "cancelled"
            ),
            func.sum(func.cast(Appointment.status == "scheduled", Integer)).label(
                "scheduled"
            ),
        )
        .join(Doctor, Department.id == Doctor.department_id)
        .join(Appointment, Doctor.id == Appointment.doctor_id)
        .group_by(Department.name)
        .order_by(func.count(Appointment.id).desc())
        .all()
    )
    return [
        {
            "department": name,
            "total": total,
            "completed": comp or 0,
            "cancelled": canc or 0,
            "scheduled": sched or 0,
        }
        for name, total, comp, canc, sched in results
    ]


@router.get("/overview")
def overview(db: Session = Depends(get_db)):
    """Dashboard overview — total counts for everything."""
    return {
        "total_departments": db.query(Department).count(),
        "total_doctors": db.query(Doctor).count(),
        "total_patients": db.query(
            func.count(func.distinct(Appointment.patient_id))
        ).scalar(),
        "total_appointments": db.query(Appointment).count(),
        "completed": db.query(Appointment)
        .filter(Appointment.status == "completed")
        .count(),
        "scheduled": db.query(Appointment)
        .filter(Appointment.status == "scheduled")
        .count(),
        "cancelled": db.query(Appointment)
        .filter(Appointment.status == "cancelled")
        .count(),
    }
