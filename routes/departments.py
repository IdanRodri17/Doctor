from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from db import SessionLocal
from models import Department, Doctor
from routes.schemas import DepartmentCreate


router = APIRouter(prefix="/departments", tags=["Departments"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/")
def list_departments(db: Session = Depends(get_db)):
    return db.query(Department).all()


@router.get("/{id}")
def get_department(id: int, db: Session = Depends(get_db)):
    dept = db.get(Department, id)
    if not dept:
        raise HTTPException(404, "Department not found")
    return dept


@router.post("/", status_code=201)
def create_department(data: DepartmentCreate, db: Session = Depends(get_db)):
    dept = Department(**data.model_dump())
    db.add(dept)
    db.commit()
    db.refresh(dept)
    return dept


@router.put("/{id}")
def update_department(id: int, data: DepartmentCreate, db: Session = Depends(get_db)):
    dept = db.get(Department, id)
    if not dept:
        raise HTTPException(404, "Department not found")
    for key, val in data.model_dump().items():
        setattr(dept, key, val)
    db.commit()
    return dept


@router.delete("/{id}")
def delete_department(id: int, db: Session = Depends(get_db)):
    dept = db.get(Department, id)
    if not dept:
        raise HTTPException(404, "Department not found")

    # Count doctors in this department directly from DB
    doctor_count = db.query(Doctor).filter(Doctor.department_id == id).count()
    if doctor_count > 0:
        raise HTTPException(400, f"Cannot delete — {doctor_count} doctors assigned")

    db.delete(dept)
    db.commit()
    return {"message": f"Department '{dept.name}' deleted"}
