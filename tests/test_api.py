# tests/test_api.py — API endpoint tests
# Run: python -m pytest tests/ -v

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from datetime import date


# ══════════════════════════════════════════
#   TEST DATABASE SETUP
# ══════════════════════════════════════════
#
#   Instead of trying to override FastAPI's Depends(),
#   we replace SessionLocal at the SOURCE (db.py).
#   Now ALL code that touches the DB uses our test database:
#   routes, CRUD, queries — everything.

SQLALCHEMY_TEST_URL = "sqlite:///./test.db"

test_engine = create_engine(
    SQLALCHEMY_TEST_URL, connect_args={"check_same_thread": False}
)

TestSession = sessionmaker(bind=test_engine)

# ── Patch BEFORE importing anything that uses the DB ──
import db as db_module

db_module.SessionLocal = TestSession  # Every get_db() now uses test DB
db_module.engine = test_engine  # create_all/drop_all use test DB

from db import Base
from models import Department, Doctor, DoctorSchedule, Patient, Appointment
from api import app

client = TestClient(app)


# ══════════════════════════════════════════
#   FIXTURES
# ══════════════════════════════════════════


@pytest.fixture(autouse=True)
def setup_database():
    """Create fresh tables before each test, drop after."""
    Base.metadata.create_all(bind=test_engine)
    yield
    Base.metadata.drop_all(bind=test_engine)


@pytest.fixture
def seed_data():
    """Insert sample data for tests that need it."""
    db = TestSession()

    dept = Department(
        name="Cardiology",
        floor_number=3,
        head_doctor_name="Dr. Sarah Cohen",
        phone_ext="301",
    )
    db.add(dept)
    db.flush()
    dept_id = dept.id

    doctor = Doctor(
        first_name="Sarah",
        last_name="Cohen",
        email="sarah.cohen@med.co.il",
        department_id=dept_id,
        specialization="Heart Surgery",
        years_experience=15,
        license_number="MD-10001",
    )
    db.add(doctor)
    db.flush()
    doctor_id = doctor.id

    schedule = DoctorSchedule(
        doctor_id=doctor_id,
        available_days="Sun,Mon,Tue,Wed",
        shift="morning",
        max_patients_per_day=15,
        office_number="301A",
        accepts_walk_ins=False,
    )
    db.add(schedule)

    patient = Patient(
        first_name="David",
        last_name="Abramov",
        id_number="200100001",
        birth_date=date(1985, 3, 15),
        phone="050-1234567",
        blood_type="A+",
        emergency_contact="Ruth Abramov 050-7654321",
    )
    db.add(patient)
    db.flush()
    patient_id = patient.id

    appointment = Appointment(
        patient_id=patient_id,
        doctor_id=doctor_id,
        appointment_date=date(2025, 1, 5),
        time_slot="09:00",
        diagnosis="Mild arrhythmia",
        prescription="Metoprolol 50mg",
        status="completed",
        follow_up_needed=True,
    )
    db.add(appointment)
    db.flush()
    appointment_id = appointment.id

    db.commit()
    db.close()

    return {
        "dept_id": dept_id,
        "doctor_id": doctor_id,
        "patient_id": patient_id,
        "appointment_id": appointment_id,
    }


# ══════════════════════════════════════════
#   DEPARTMENT TESTS
# ══════════════════════════════════════════


class TestDepartments:
    """Test CRUD operations on /departments endpoints."""

    def test_list_departments_empty(self):
        """Empty database should return empty list."""
        response = client.get("/departments")
        assert response.status_code == 200
        assert response.json() == []

    def test_create_department(self):
        """POST /departments should create and return new department."""
        data = {
            "name": "Neurology",
            "floor_number": 4,
            "head_doctor_name": "Dr. Amit Levy",
            "phone_ext": "401",
        }
        response = client.post("/departments", json=data)
        assert response.status_code == 201
        result = response.json()
        assert result["name"] == "Neurology"
        assert result["floor_number"] == 4
        assert "id" in result

    def test_create_department_missing_fields(self):
        """POST with missing required fields should return 422."""
        data = {"name": "Neurology"}
        response = client.post("/departments", json=data)
        assert response.status_code == 422

    def test_get_department_by_id(self, seed_data):
        """GET /departments/{id} should return the correct department."""
        dept_id = seed_data["dept_id"]
        response = client.get(f"/departments/{dept_id}")
        assert response.status_code == 200
        assert response.json()["name"] == "Cardiology"

    def test_get_department_not_found(self):
        """GET /departments/999 should return 404."""
        response = client.get("/departments/999")
        assert response.status_code == 404

    def test_update_department(self, seed_data):
        """PUT /departments/{id} should update fields."""
        dept_id = seed_data["dept_id"]
        data = {
            "name": "Cardiology Updated",
            "floor_number": 5,
            "head_doctor_name": "Dr. New Boss",
            "phone_ext": "501",
        }
        response = client.put(f"/departments/{dept_id}", json=data)
        assert response.status_code == 200

    def test_delete_department_with_doctors(self, seed_data):
        """DELETE should fail if department has assigned doctors."""
        dept_id = seed_data["dept_id"]
        response = client.delete(f"/departments/{dept_id}")
        assert response.status_code == 400

    def test_delete_department_success(self):
        """DELETE should work on empty department."""
        create_resp = client.post(
            "/departments", json={"name": "Empty Dept", "floor_number": 9}
        )
        dept_id = create_resp.json()["id"]
        response = client.delete(f"/departments/{dept_id}")
        assert response.status_code == 200

        get_resp = client.get(f"/departments/{dept_id}")
        assert get_resp.status_code == 404


# ══════════════════════════════════════════
#   DOCTOR TESTS
# ══════════════════════════════════════════


class TestDoctors:
    """Test /doctors endpoints."""

    def test_list_doctors(self, seed_data):
        """GET /doctors should return doctors with department name."""
        response = client.get("/doctors")
        assert response.status_code == 200
        doctors = response.json()
        assert len(doctors) == 1
        assert doctors[0]["first_name"] == "Sarah"
        assert doctors[0]["department_name"] == "Cardiology"

    def test_get_doctor_detail_with_schedule(self, seed_data):
        """GET /doctors/{id} should include schedule (1:1)."""
        doctor_id = seed_data["doctor_id"]
        response = client.get(f"/doctors/{doctor_id}")
        assert response.status_code == 200
        result = response.json()
        assert result["department_name"] == "Cardiology"
        assert result["schedule"] is not None
        assert result["schedule"]["shift"] == "morning"
        assert result["schedule"]["office_number"] == "301A"

    def test_get_doctor_not_found(self):
        """GET /doctors/999 should return 404."""
        response = client.get("/doctors/999")
        assert response.status_code == 404


# ══════════════════════════════════════════
#   APPOINTMENT TESTS
# ══════════════════════════════════════════


class TestAppointments:
    """Test /appointments endpoints."""

    def test_list_appointments(self, seed_data):
        """GET /appointments should return appointments with names."""
        response = client.get("/appointments")
        assert response.status_code == 200
        appointments = response.json()
        assert len(appointments) == 1
        assert "David Abramov" in appointments[0]["patient"]
        assert "Dr. Sarah Cohen" in appointments[0]["doctor"]

    def test_filter_by_status(self, seed_data):
        """GET /appointments?status=completed should filter."""
        response = client.get("/appointments?status=completed")
        assert response.status_code == 200
        assert len(response.json()) == 1

        response = client.get("/appointments?status=cancelled")
        assert response.status_code == 200
        assert len(response.json()) == 0


# ══════════════════════════════════════════
#   ANALYTICS TESTS
# ══════════════════════════════════════════


class TestAnalytics:
    """Test /analytics endpoints."""

    def test_overview(self, seed_data):
        """GET /analytics/overview should return correct counts."""
        response = client.get("/analytics/overview")
        assert response.status_code == 200
        data = response.json()
        assert data["total_departments"] == 1
        assert data["total_doctors"] == 1
        assert data["total_appointments"] == 1
        assert data["completed"] == 1
        assert data["scheduled"] == 0

    def test_busiest_doctors(self, seed_data):
        """GET /analytics/busiest-doctors should rank by completed."""
        response = client.get("/analytics/busiest-doctors")
        assert response.status_code == 200
        doctors = response.json()
        assert len(doctors) == 1
        assert doctors[0]["completed"] == 1
        assert "Sarah Cohen" in doctors[0]["doctor"]
