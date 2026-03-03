# routes/schemas.py — Pydantic schemas for request/response validation

from pydantic import BaseModel
from datetime import date
from typing import Optional


# ── Department Schemas ──


class DepartmentCreate(BaseModel):
    name: str
    floor_number: int
    head_doctor_name: Optional[str] = None
    phone_ext: Optional[str] = None


class DepartmentOut(BaseModel):
    id: int
    name: str
    floor_number: int
    head_doctor_name: Optional[str] = None
    phone_ext: Optional[str] = None

    class Config:
        from_attributes = True  # Allows creating from SQLAlchemy objects


# ── Doctor Schemas ──


class DoctorCreate(BaseModel):
    first_name: str
    last_name: str
    email: str
    department_id: int
    specialization: str
    years_experience: int
    license_number: str


class DoctorOut(BaseModel):
    id: int
    first_name: str
    last_name: str
    email: str
    specialization: str
    years_experience: int
    license_number: str
    department_name: str  # Populated from JOIN


class ScheduleOut(BaseModel):
    available_days: str
    shift: str
    max_patients_per_day: int
    office_number: Optional[str] = None
    accepts_walk_ins: bool

    class Config:
        from_attributes = True


class DoctorDetailOut(BaseModel):
    id: int
    first_name: str
    last_name: str
    email: str
    specialization: str
    years_experience: int
    license_number: str
    department_name: str
    schedule: Optional[ScheduleOut] = None


# ── Patient Schemas ──


class PatientCreate(BaseModel):
    first_name: str
    last_name: str
    id_number: str
    birth_date: date
    phone: str
    blood_type: Optional[str] = None
    emergency_contact: Optional[str] = None


class PatientOut(BaseModel):
    id: int
    first_name: str
    last_name: str
    id_number: str
    birth_date: date
    phone: str
    blood_type: Optional[str] = None
    emergency_contact: Optional[str] = None

    class Config:
        from_attributes = True


# ── Appointment Schemas ──


class AppointmentCreate(BaseModel):
    patient_id: int
    doctor_id: int
    appointment_date: date
    time_slot: str
    diagnosis: Optional[str] = None
    prescription: Optional[str] = None
    status: str = "scheduled"
    follow_up_needed: bool = False
    notes: Optional[str] = None


class AppointmentOut(BaseModel):
    id: int
    date: str
    time: str
    status: str
    diagnosis: Optional[str] = None
    patient: str  # "FirstName LastName"
    doctor: str  # "Dr. FirstName LastName"
