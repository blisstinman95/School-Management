# School Management System (FastAPI)

A simple school management system to manage student records, fee payments, and payroll for employees.

## Features
- Students: CRUD, fee payments, payment summary
- Employees: CRUD
- Payroll: Run payroll and view records

## Tech Stack
- FastAPI, SQLAlchemy 2.x, Pydantic v2, SQLite

## Quick Start

### 1) Install dependencies
```bash
pip install -r requirements.txt
```

### 2) Run the server
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Database will be created as `school.db` in the project root on first start.

### 3) Explore the API
- Docs: http://localhost:8000/docs
- Health: http://localhost:8000/healthz

## API Overview

- `POST /students` — create student
- `GET /students` — list students
- `GET /students/{id}` — get student
- `PATCH /students/{id}` — update student
- `DELETE /students/{id}` — delete student
- `POST /students/{id}/payments` — create fee payment
- `GET /students/{id}/payments` — list fee payments
- `GET /students/{id}/payments/summary` — fee payment totals

- `POST /employees` — create employee
- `GET /employees` — list employees
- `GET /employees/{id}` — get employee
- `PATCH /employees/{id}` — update employee
- `DELETE /employees/{id}` — delete employee

- `POST /payroll/run` — create payroll record for a period
- `GET /payroll/records` — list payroll records
- `GET /payroll/records/{id}` — get payroll record

## Notes
- This is a minimal reference implementation. Add auth, validation rules,
  and business logic as needed.
