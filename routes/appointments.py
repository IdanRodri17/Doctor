# routes/appointments.py — Appointment endpoints

from fastapi import APIRouter, HTTPException, Depends
from typing import Optional
from sqlalchemy.orm import Session
from models import Appointment, Patient, Doctor
from dependencies import get_db

router = APIRouter(prefix="/appointments", tags=["Appointments"])


@router.get("/")
def list_appointments(
    status: Optional[str] = None,
    doctor_id: Optional[int] = None,
    patient_id: Optional[int] = None,
    db: Session = Depends(get_db),
):
    """
    Get all appointments with patient and doctor names.
    Optional filters: ?status=completed&doctor_id=1&patient_id=3
    """
    query = db.query(Appointment, Patient, Doctor).join(Patient).join(Doctor)

    if status:
        query = query.filter(Appointment.status == status)
    if doctor_id:
        query = query.filter(Appointment.doctor_id == doctor_id)
    if patient_id:
        query = query.filter(Appointment.patient_id == patient_id)

    results = query.order_by(Appointment.appointment_date.desc()).all()

    return [
        {
            "id": a.id,
            "date": str(a.appointment_date),
            "time": a.time_slot,
            "status": a.status,
            "diagnosis": a.diagnosis,
            "prescription": a.prescription,
            "follow_up_needed": a.follow_up_needed,
            "notes": a.notes,
            "patient": f"{p.first_name} {p.last_name}",
            "doctor": f"Dr. {d.first_name} {d.last_name}",
        }
        for a, p, d in results
    ]


@router.get("/{id}")
def get_appointment(id: int, db: Session = Depends(get_db)):
    """Get a single appointment with full details."""
    result = (
        db.query(Appointment, Patient, Doctor)
        .join(Patient)
        .join(Doctor)
        .filter(Appointment.id == id)
        .first()
    )

    if not result:
        raise HTTPException(404, "Appointment not found")

    a, p, d = result
    return {
        "id": a.id,
        "date": str(a.appointment_date),
        "time": a.time_slot,
        "status": a.status,
        "diagnosis": a.diagnosis,
        "prescription": a.prescription,
        "follow_up_needed": a.follow_up_needed,
        "notes": a.notes,
        "patient": {
            "id": p.id,
            "name": f"{p.first_name} {p.last_name}",
            "phone": p.phone,
            "blood_type": p.blood_type,
        },
        "doctor": {
            "id": d.id,
            "name": f"Dr. {d.first_name} {d.last_name}",
            "specialization": d.specialization,
        },
    }
