from sqlalchemy import (
    Column,
    Integer,
    String,
    Boolean,
    Date,
    Text,
    ForeignKey,
    CheckConstraint,
)
from sqlalchemy.orm import relationship
from db import Base


class Department(Base):
    __tablename__ = "departments"

    id = Column(Integer, primary_key=True)
    name = Column(String(100), unique=True, nullable=False)
    floor_number = Column(Integer, nullable=False)
    head_doctor_name = Column(String(100))
    phone_ext = Column(String(10))

    # Relationship: this department has MANY doctors
    doctors = relationship("Doctor", back_populates="department")

    def __repr__(self):
        return f"<Department {self.name}>"


class Doctor(Base):
    __tablename__ = "doctors"

    id = Column(Integer, primary_key=True)
    first_name = Column(String(50), nullable=False)
    last_name = Column(String(50), nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    department_id = Column(Integer, ForeignKey("departments.id"), nullable=False)
    specialization = Column(String(100), nullable=False)
    years_experience = Column(Integer, nullable=False)
    license_number = Column(String(20), unique=True, nullable=False)

    # Relationships
    department = relationship("Department", back_populates="doctors")
    schedule = relationship("DoctorSchedule", back_populates="doctor", uselist=False)
    appointments = relationship("Appointment", back_populates="doctor")

    def __repr__(self):
        return f"<Dr. {self.first_name} {self.last_name}>"


class DoctorSchedule(Base):
    __tablename__ = "doctor_schedules"

    id = Column(Integer, primary_key=True)
    doctor_id = Column(Integer, ForeignKey("doctors.id"), unique=True, nullable=False)
    available_days = Column(String(50), nullable=False)
    shift = Column(String(20), nullable=False)
    max_patients_per_day = Column(Integer, default=20)
    office_number = Column(String(10))
    accepts_walk_ins = Column(Boolean, default=False)

    __tableargs__ = (
        CheckConstraint(
            "shift IN ('morning', 'afternoon', 'evening')", name="chk_schedule_shift"
        ),
    )

    doctor = relationship("Doctor", back_populates="schedule")

    def __repr__(self):
        return f"<Schedule Doctor#{self.doctor_id} {self.shift}>"


class Patient(Base):
    __tablename__ = "patients"
    id = Column(Integer, primary_key=True)
    first_name = Column(String(50), nullable=False)
    last_name = Column(String(50), nullable=False)
    id_number = Column(String(20), unique=True, nullable=False)
    birth_date = Column(Date, nullable=False)
    phone = Column(String(20))
    blood_type = Column(String(5))
    emergency_contact = Column(String(100))

    __table_args__ = (
        CheckConstraint(
            "blood_type IN ('A+', 'A-', 'B+', 'B-', 'AB+', 'AB-', 'O+', 'O-')",
            name="chk_patient_blood_type",
        ),
    )

    appointments = relationship("Appointment", back_populates="patient")

    def __repr__(self):
        return f"<Patient {self.first_name} {self.last_name}>"


class Appointment(Base):
    __tablename__ = "appointments"
    id = Column(Integer, primary_key=True)
    patient_id = Column(Integer, ForeignKey("patients.id"), nullable=False)
    doctor_id = Column(Integer, ForeignKey("doctors.id"), nullable=False)
    appointment_date = Column(Date, nullable=False)
    time_slot = Column(String(20), nullable=False)
    diagnosis = Column(Text)
    prescription = Column(Text)
    status = Column(String(20), nullable=False, default="scheduled")
    follow_up_needed = Column(Boolean, default=False)
    notes = Column(Text)

    __table_args__ = (
        CheckConstraint(
            "status IN ('scheduled', 'completed', 'cancelled', 'no_show')",
            name="chk_appointment_status",
        ),
    )

    patient = relationship("Patient", back_populates="appointments")
    doctor = relationship("Doctor", back_populates="appointments")

    def __repr__(self):
        return f"<Appointment {self.appointment_date} {self.status}>"


if __name__ == "__main__":
    from db import engine

    Base.metadata.create_all(engine)
    print("All tables created successfully")
