from __future__ import annotations

from fastapi import FastAPI
from sqlalchemy import text

from .db import Base, engine
from .models import Student, Employee, PayrollRecord, FeePayment  # noqa: F401
from .routers import students, employees, payroll


app = FastAPI(title="School Management System", version="0.1.0")


@app.on_event("startup")
def on_startup() -> None:
    # Create DB tables
    Base.metadata.create_all(bind=engine)


@app.get("/healthz")
def healthz():
    return {"status": "ok"}


app.include_router(students.router)
app.include_router(employees.router)
app.include_router(payroll.router)
