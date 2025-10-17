from __future__ import annotations

from datetime import date, datetime
from typing import Optional, List

from pydantic import BaseModel, ConfigDict, Field


# -----------------
# Students
# -----------------

class StudentBase(BaseModel):
    first_name: str
    last_name: str
    date_of_birth: Optional[date] = None
    class_name: Optional[str] = None
    guardian_name: Optional[str] = None
    guardian_contact: Optional[str] = None
    address: Optional[str] = None
    enrollment_date: Optional[date] = None
    is_active: Optional[bool] = True


class StudentCreate(StudentBase):
    first_name: str = Field(..., min_length=1)
    last_name: str = Field(..., min_length=1)


class StudentUpdate(BaseModel):
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    date_of_birth: Optional[date] = None
    class_name: Optional[str] = None
    guardian_name: Optional[str] = None
    guardian_contact: Optional[str] = None
    address: Optional[str] = None
    enrollment_date: Optional[date] = None
    is_active: Optional[bool] = None


class StudentOut(StudentBase):
    id: int
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


# -----------------
# Fee Payments
# -----------------

class FeePaymentBase(BaseModel):
    student_id: int
    amount: float
    method: Optional[str] = "cash"
    reference: Optional[str] = None
    paid_on: Optional[date] = None
    notes: Optional[str] = None


class FeePaymentCreate(FeePaymentBase):
    pass


class FeePaymentOut(FeePaymentBase):
    id: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class StudentFeeSummary(BaseModel):
    student_id: int
    total_payments: float
    payments_count: int


# -----------------
# Employees
# -----------------

class EmployeeBase(BaseModel):
    first_name: str
    last_name: str
    role: str
    base_salary: float
    hire_date: Optional[date] = None
    is_active: Optional[bool] = True


class EmployeeCreate(EmployeeBase):
    pass


class EmployeeUpdate(BaseModel):
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    role: Optional[str] = None
    base_salary: Optional[float] = None
    hire_date: Optional[date] = None
    is_active: Optional[bool] = None


class EmployeeOut(EmployeeBase):
    id: int
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


# -----------------
# Payroll
# -----------------

class PayrollCreate(BaseModel):
    employee_id: int
    period_start_date: date
    period_end_date: date
    gross_pay: float
    tax: float = 0.0
    other_deductions: float = 0.0
    paid_on: Optional[date] = None
    notes: Optional[str] = None


class PayrollOut(BaseModel):
    id: int
    employee_id: int
    period_start_date: date
    period_end_date: date
    gross_pay: float
    tax: float
    other_deductions: float
    net_pay: float
    paid_on: Optional[date]
    notes: Optional[str]
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
