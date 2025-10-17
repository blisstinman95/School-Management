from __future__ import annotations

from datetime import date
from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from ..db import get_db
from ..models import Employee, PayrollRecord
from ..schemas import PayrollCreate, PayrollOut

router = APIRouter(prefix="/payroll", tags=["payroll"])


def _compute_net_pay(gross_pay: float, tax: float, other_deductions: float) -> float:
    return round(float(gross_pay) - float(tax) - float(other_deductions), 2)


@router.post("/run", response_model=PayrollOut, status_code=status.HTTP_201_CREATED)
def run_payroll(payload: PayrollCreate, db: Session = Depends(get_db)):
    employee = db.get(Employee, payload.employee_id)
    if not employee:
        raise HTTPException(status_code=404, detail="Employee not found")

    net_pay = _compute_net_pay(payload.gross_pay, payload.tax, payload.other_deductions)

    record = PayrollRecord(
        employee_id=payload.employee_id,
        period_start_date=payload.period_start_date,
        period_end_date=payload.period_end_date,
        gross_pay=payload.gross_pay,
        tax=payload.tax,
        other_deductions=payload.other_deductions,
        net_pay=net_pay,
        paid_on=payload.paid_on,
        notes=payload.notes,
    )

    db.add(record)
    db.commit()
    db.refresh(record)
    return record


@router.get("/records", response_model=List[PayrollOut])
def list_payroll_records(db: Session = Depends(get_db)):
    records = db.execute(select(PayrollRecord)).scalars().all()
    return records


@router.get("/records/{record_id}", response_model=PayrollOut)
def get_payroll_record(record_id: int, db: Session = Depends(get_db)):
    record = db.get(PayrollRecord, record_id)
    if not record:
        raise HTTPException(status_code=404, detail="Payroll record not found")
    return record
