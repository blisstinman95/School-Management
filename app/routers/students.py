from __future__ import annotations

from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from ..db import get_db
from ..models import Student, FeePayment
from ..schemas import (
    StudentCreate,
    StudentUpdate,
    StudentOut,
    FeePaymentCreate,
    FeePaymentOut,
    StudentFeeSummary,
)

router = APIRouter(prefix="/students", tags=["students"])


@router.post("/", response_model=StudentOut, status_code=status.HTTP_201_CREATED)
def create_student(payload: StudentCreate, db: Session = Depends(get_db)):
    student = Student(**payload.model_dump(exclude_unset=True))
    db.add(student)
    db.commit()
    db.refresh(student)
    return student


@router.get("/", response_model=List[StudentOut])
def list_students(db: Session = Depends(get_db)):
    students = db.execute(select(Student)).scalars().all()
    return students


@router.get("/{student_id}", response_model=StudentOut)
def get_student(student_id: int, db: Session = Depends(get_db)):
    student = db.get(Student, student_id)
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    return student


@router.patch("/{student_id}", response_model=StudentOut)
def update_student(student_id: int, payload: StudentUpdate, db: Session = Depends(get_db)):
    student = db.get(Student, student_id)
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    for key, value in payload.model_dump(exclude_unset=True).items():
        setattr(student, key, value)

    db.add(student)
    db.commit()
    db.refresh(student)
    return student


@router.delete("/{student_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_student(student_id: int, db: Session = Depends(get_db)):
    student = db.get(Student, student_id)
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    db.delete(student)
    db.commit()
    return None


# -------------
# Fee payments for a student
# -------------

@router.post("/{student_id}/payments", response_model=FeePaymentOut, status_code=status.HTTP_201_CREATED)
def create_fee_payment(student_id: int, payload: FeePaymentCreate, db: Session = Depends(get_db)):
    if student_id != payload.student_id:
        raise HTTPException(status_code=400, detail="student_id mismatch between path and body")

    student = db.get(Student, student_id)
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    payment = FeePayment(**payload.model_dump(exclude_unset=True))
    db.add(payment)
    db.commit()
    db.refresh(payment)
    return payment


@router.get("/{student_id}/payments", response_model=List[FeePaymentOut])
def list_fee_payments(student_id: int, db: Session = Depends(get_db)):
    student = db.get(Student, student_id)
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    payments = db.execute(
        select(FeePayment).where(FeePayment.student_id == student_id)
    ).scalars().all()
    return payments


@router.get("/{student_id}/payments/summary", response_model=StudentFeeSummary)
def student_fee_summary(student_id: int, db: Session = Depends(get_db)):
    student = db.get(Student, student_id)
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    result = db.execute(
        select(
            func.coalesce(func.sum(FeePayment.amount), 0),
            func.count(FeePayment.id),
        ).where(FeePayment.student_id == student_id)
    ).first()

    total_amount = float(result[0] or 0)
    count = int(result[1] or 0)

    return StudentFeeSummary(student_id=student_id, total_payments=total_amount, payments_count=count)
