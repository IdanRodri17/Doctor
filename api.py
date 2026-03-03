# api.py — FastAPI main app
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from routes.departments import router as departments_router
from routes.doctors import router as doctors_router
from routes.patients import router as patients_router
from routes.appointments import router as appointments_router
from routes.analytics import router as analytics_router

app = FastAPI(title="🏥 DocTor API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register all routers
app.include_router(departments_router)
app.include_router(doctors_router)
app.include_router(patients_router)
app.include_router(appointments_router)
app.include_router(analytics_router)
