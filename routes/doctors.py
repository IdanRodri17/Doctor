# routes/doctors.py — Doctor endpoints

from fastapi import APIRouter, HTTPException, Depends
from typing import Optional
from sqlalchemy.orm import Session
from models import Doctor, Department
from dependencies import get_db

router = APIRouter(prefix="/doctors", tags=["Doctors"])


@router.get("/")
def list_doctors(department_id: Optional[int] = None, db: Session = Depends(get_db)):
    """
    Get all doctors with their department name.
    Optional filter: ?department_id=3
    """
    query = db.query(Doctor, Department.name).join(Department)
    if department_id:
        query = query.filter(Doctor.department_id == department_id)
    results = query.all()
    return [
        {
            "id": doc.id,
            "first_name": doc.first_name,
            "last_name": doc.last_name,
            "email": doc.email,
            "specialization": doc.specialization,
            "years_experience": doc.years_experience,
            "license_number": doc.license_number,
            "department_name": dept_name,
        }
        for doc, dept_name in results
    ]


@router.get("/{id}")
def get_doctor(id: int, db: Session = Depends(get_db)):
    """Get a single doctor with department + schedule info."""
    doc = db.get(Doctor, id)
    if not doc:
        raise HTTPException(404, "Doctor not found")
    return {
        "id": doc.id,
        "first_name": doc.first_name,
        "last_name": doc.last_name,
        "email": doc.email,
        "specialization": doc.specialization,
        "years_experience": doc.years_experience,
        "license_number": doc.license_number,
        "department_name": doc.department.name,
        "schedule": (
            {
                "available_days": doc.schedule.available_days,
                "shift": doc.schedule.shift,
                "max_patients_per_day": doc.schedule.max_patients_per_day,
                "office_number": doc.schedule.office_number,
                "accepts_walk_ins": doc.schedule.accepts_walk_ins,
            }
            if doc.schedule
            else None
        ),
    }
