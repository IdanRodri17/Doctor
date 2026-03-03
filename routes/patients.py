# routes/patients.py — Patient endpoints

from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from models import Patient, Appointment, Doctor
from dependencies import get_db

router = APIRouter(prefix="/patients", tags=["Patients"])


@router.get("/")
def list_patients(db: Session = Depends(get_db)):
    """Get all patients."""
    return db.query(Patient).all()


@router.get("/{id}")
def get_patient(id: int, db: Session = Depends(get_db)):
    """Get a single patient with their appointment history."""
    patient = db.get(Patient, id)
    if not patient:
        raise HTTPException(404, "Patient not found")

    appointments = (
        db.query(Appointment, Doctor)
        .join(Doctor, Appointment.doctor_id == Doctor.id)
        .filter(Appointment.patient_id == id)
        .order_by(Appointment.appointment_date.desc())
        .all()
    )

    return {
        "id": patient.id,
        "first_name": patient.first_name,
        "last_name": patient.last_name,
        "id_number": patient.id_number,
        "birth_date": str(patient.birth_date),
        "phone": patient.phone,
        "blood_type": patient.blood_type,
        "emergency_contact": patient.emergency_contact,
        "appointments": [
            {
                "id": a.id,
                "date": str(a.appointment_date),
                "time": a.time_slot,
                "doctor": f"Dr. {d.first_name} {d.last_name}",
                "diagnosis": a.diagnosis,
                "status": a.status,
                "follow_up_needed": a.follow_up_needed,
            }
            for a, d in appointments
        ],
    }
