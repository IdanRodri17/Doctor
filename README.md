# 🏥 DocTor (דוקתור) — Hospital Management System

A full-stack hospital staff & patient management system featuring a PostgreSQL database, CLI interface with full CRUD operations, and a FastAPI REST API with industry-standard router architecture.

> Built as the SQL Module final project — demonstrating mastery of relational databases, ORM patterns, and modern Python web frameworks.

---

## 📐 Database Schema — 5 Tables, 3 Relationship Types

```
┌─────────────────┐     1:N     ┌──────────────────┐
│   departments   │◄────────────│     doctors       │
│─────────────────│             │──────────────────│
│ id (PK)         │             │ id (PK)          │
│ name (UNIQUE)   │             │ first_name       │
│ floor_number    │             │ last_name        │
│ head_doctor     │             │ email (UNIQUE)   │
│ phone_ext       │             │ department_id(FK)│
└─────────────────┘             │ specialization   │
                                │ years_experience │
                                │ license_no (UNQ) │
                                └──────┬───────────┘
                                       │ 1:1
                                       ▼
                                ┌──────────────────┐
                                │ doctor_schedules  │
                                │──────────────────│
                                │ id (PK)          │
                                │ doctor_id(FK,UNQ)│
                                │ available_days   │
                                │ shift            │
                                │ max_patients_day │
                                │ office_number    │
                                │ accepts_walk_ins │
                                └──────────────────┘

┌──────────────────┐    N:M     ┌──────────────────┐
│    patients      │◄──────────►│     doctors       │
│──────────────────│  (via)     │                  │
│ id (PK)          │            │                  │
│ first_name       │  ┌─────────────────────┐      │
│ last_name        │  │    appointments      │      │
│ id_number (UNQ)  │  │─────────────────────│      │
│ birth_date       │  │ id (PK)             │      │
│ phone            │  │ patient_id (FK)     │      │
│ blood_type       │  │ doctor_id (FK)      │      │
│ emergency_contact│  │ appointment_date    │      │
└──────────────────┘  │ time_slot           │      │
                      │ diagnosis           │      │
                      │ prescription        │      │
                      │ status (CHECK)      │      │
                      │ follow_up_needed    │      │
                      │ notes               │      │
                      └─────────────────────┘
```

| Relationship | Tables | Mechanism |
|:---:|:---|:---|
| **1:1** | Doctor ↔ DoctorSchedule | `UNIQUE` FK + `uselist=False` |
| **1:N** | Department → Doctors | `ForeignKey` + `back_populates` |
| **N:M** | Patients ↔ Doctors | Appointments bridge table |

---

## 🏛️ System Architecture

```mermaid
graph TB
    subgraph Frontend["🌐 Clients"]
        CLI["💻 CLI App<br/>(app.py)"]
        API_CLIENT["🌍 Any HTTP Client<br/>(Browser / React / Postman)"]
    end

    subgraph Backend["⚙️ Backend"]
        CRUD["📁 crud/<br/>departments.py<br/>doctors.py<br/>patients.py<br/>appointments.py"]
        QUERIES["📊 queries.py<br/>5 Business Reports"]
        FASTAPI["🚀 FastAPI<br/>(api.py)"]
        ROUTERS["📁 routes/<br/>departments.py<br/>doctors.py<br/>patients.py<br/>appointments.py<br/>analytics.py"]
        SCHEMAS["✅ Pydantic<br/>(schemas.py)"]
    end

    subgraph Data["🗄️ Data Layer"]
        CTX["🔒 Context Manager<br/>(db.py)"]
        DEPS["🔗 Depends(get_db)<br/>(dependencies.py)"]
        ORM["🐍 SQLAlchemy ORM<br/>(models.py)"]
        DB[("🐘 PostgreSQL<br/>5 Tables")]
    end

    CLI --> CRUD
    CLI --> QUERIES
    CRUD --> CTX
    QUERIES --> CTX

    API_CLIENT -->|"HTTP Request"| FASTAPI
    FASTAPI --> ROUTERS
    ROUTERS --> SCHEMAS
    ROUTERS --> DEPS

    CTX --> ORM
    DEPS --> ORM
    ORM -->|"SQL"| DB

    style Frontend fill:#1e1b4b,stroke:#818cf8,color:#e0e7ff
    style Backend fill:#172554,stroke:#60a5fa,color:#dbeafe
    style Data fill:#052e16,stroke:#4ade80,color:#dcfce7
    style DB fill:#f59e0b,stroke:#d97706,color:#1e1b4b
```

> **Two entry points, one database:** The CLI and FastAPI both talk to the same PostgreSQL database through SQLAlchemy — data created by one is visible to the other.

---

## 🏗️ Tech Stack

| Layer | Technology | Purpose |
|:---|:---|:---|
| **Database** | PostgreSQL | Relational data with CHECK constraints |
| **ORM** | SQLAlchemy | Python ↔ SQL mapping with safe sessions |
| **CLI** | Python | Menu-driven CRUD + business reports |
| **API** | FastAPI + Routers | REST endpoints with auto-generated docs |
| **Validation** | Pydantic | Automatic request validation |

---

## 📂 Project Structure

```
doctor/
├── db.py                  # Engine + Session + Context Manager (Bonus A)
├── models.py              # 5 SQLAlchemy ORM models
├── seed.py                # Realistic Israeli hospital data
├── app.py                 # CLI application (main entry point)
├── queries.py             # 5 business queries with JOINs
├── utils.py               # Input validation + table formatting
│
├── crud/                  # CRUD operations — one module per entity
│   ├── __init__.py
│   ├── departments.py
│   ├── doctors.py
│   ├── patients.py
│   └── appointments.py
│
├── api.py                 # FastAPI app entry point (Bonus C)
├── dependencies.py        # Shared DB dependency for API
└── routes/                # FastAPI routers — one per entity
    ├── __init__.py
    ├── schemas.py         # Pydantic validation models
    ├── departments.py     # Full CRUD endpoints
    ├── doctors.py         # GET + detail with schedule
    ├── patients.py        # GET + nested appointments
    ├── appointments.py    # GET + status/doctor filtering
    └── analytics.py       # Business intelligence endpoints
```

---

## 🚀 Setup & Run

### Prerequisites
- Python 3.10+
- PostgreSQL installed and running

### Installation

```bash
# Clone the repository
git clone https://github.com/YOUR_USERNAME/doctor.git
cd doctor

# Create virtual environment
python -m venv .venv
.venv\Scripts\activate          # Windows
# source .venv/bin/activate     # Mac/Linux

# Install dependencies
pip install -r requirements.txt
```

### Database Setup

```sql
-- In psql or pgAdmin:
CREATE DATABASE doctor;
```

```bash
# Create .env file in project root:
DATABASE_URL=postgresql://postgres:YOUR_PASSWORD@localhost:5432/doctor
```

```bash
# Seed the database with sample data
python seed.py
```

### Run the CLI

```bash
python app.py
```

### Run the API (Bonus C)

```bash
fastapi dev api.py
# API docs → http://localhost:8000/docs
```

---

## 💻 CLI Features

```
╔══════════════════════════════════════════╗
║  🏥  DOCTOR — Hospital Management       ║
╠══════════════════════════════════════════╣
║  1. 🏛️  Manage Departments               ║
║  2. 👨‍⚕️  Manage Doctors                   ║
║  3. 🧑  Manage Patients                  ║
║  4. 📅  Manage Appointments              ║
║  5. 📊  Business Reports                 ║
║  6. 🌱  Seed Database                    ║
║  0. Exit                                 ║
╚══════════════════════════════════════════╝
```

- **Full CRUD** for all 4 entities (Create, Read, Update, Delete)
- **Input validation** with type checking and range limits
- **Formatted tables** for clean data display
- **Business rules** enforced (e.g., cannot delete department with assigned doctors)
- **Dictionary dispatch pattern** — menus built with a higher-order function instead of if/elif chains

---

## 📊 Business Reports — 5 Queries

| # | Query | SQL Concepts |
|:---:|:---|:---|
| 1 | Doctor profiles with schedules | `JOIN` (1:1) |
| 2 | Department staff list | `JOIN` (1:N) |
| 3 | Patient full visit history | `JOIN` (N:M via bridge) |
| 4 | Top 5 busiest doctors | `JOIN` + `GROUP BY` + `COUNT` |
| 5 | Department load analysis | `JOIN` + `GROUP BY` + conditional `SUM` |

---

## 🌐 API Endpoints (Bonus C)

| Method | Endpoint | Description |
|:---:|:---|:---|
| `GET` | `/departments` | List all departments |
| `GET` | `/departments/{id}` | Get department by ID |
| `POST` | `/departments` | Create new department |
| `PUT` | `/departments/{id}` | Update department |
| `DELETE` | `/departments/{id}` | Delete department |
| `GET` | `/doctors` | List doctors (filter by `?department_id=`) |
| `GET` | `/doctors/{id}` | Doctor detail + schedule |
| `GET` | `/patients` | List all patients |
| `GET` | `/patients/{id}` | Patient detail + appointments |
| `GET` | `/appointments` | List appointments (filter by `?status=` / `?doctor_id=`) |
| `GET` | `/analytics/busiest-doctors` | Top doctors by completed appointments |
| `GET` | `/analytics/department-load` | Appointments per department |
| `GET` | `/analytics/overview` | Dashboard stats |

> Auto-generated interactive docs available at `http://localhost:8000/docs`

---

## ✅ Bonuses Implemented

- [x] **Bonus A** — Context Manager for safe database sessions (auto-commit / rollback / close)
- [x] **Bonus C** — FastAPI REST API with industry-standard router architecture
- [x] **Extra** — Pydantic validation schemas for all API inputs
- [x] **Extra** — Analytics/dashboard endpoints for business intelligence

---

## 🌱 Sample Data

The seed script populates the database with realistic Israeli hospital data:

- **5** departments (Cardiology, Neurology, Orthopedics, Pediatrics, Emergency)
- **10** doctors with schedules (1:1 relationship)
- **15** patients with Israeli names and ID numbers
- **30** appointments spanning Jan–Mar 2025
  - Includes: completed, scheduled, cancelled, and no-show statuses
  - Includes: follow-up chains and multi-doctor patient histories

---

## 🔑 Key Technical Decisions

| Decision | Why |
|:---|:---|
| PostgreSQL over SQLite | CHECK constraints, UNIQUE enforcement, concurrent access |
| SQLAlchemy ORM over raw SQL | SQL injection protection, database-agnostic code |
| Context Manager pattern | DRY — write session safety once, reuse everywhere |
| FastAPI over Flask | Auto validation with Pydantic, auto-generated docs |
| Router architecture | Separation of concerns — one file per entity |
| Dictionary dispatch (CLI) | Higher-order function pattern — eliminates if/elif chains |

---

## 🧪 Testing

The project includes API endpoint tests using `pytest` and FastAPI's `TestClient`.

```bash
# Install test dependency
pip install pytest

# Run all tests
pytest tests/ -v
```

Tests use an **in-memory SQLite database** — no PostgreSQL needed to run them. This is achieved by overriding FastAPI's `get_db` dependency with a test database session.

Tests cover:
- **Department CRUD** — create, read, update, delete + validation errors + business rules
- **Doctor endpoints** — list with JOIN, detail with nested schedule (1:1)
- **Appointment filtering** — filter by status query parameter
- **Analytics** — overview counts, busiest doctors ranking

---

## 📜 License

This project was built as part of the **CyberPro AI Israel** bootcamp — SQL Module final project.
test
