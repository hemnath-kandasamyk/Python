"""Employee API Server - FastAPI app exposing CRUD, search and filter endpoints."""
import logging
from typing import Optional

from fastapi import FastAPI, HTTPException, Query, Request, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

import database
from models import (
    EmployeeCreate,
    EmployeeListResponse,
    EmployeeResponse,
    EmployeeUpdate,
    MessageResponse,
)

logger = logging.getLogger("employee_api")

app = FastAPI(
    title="Employee API Server",
    description="REST API for the Smart Data Explorer learning project.",
    version="1.0.0",
)


# ---------- Error handlers ----------
@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    return JSONResponse(
        status_code=exc.status_code,
        content={"status": "error", "message": exc.detail},
    )


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    errors = [
        {"field": ".".join(str(p) for p in err["loc"][1:]) or "request", "message": err["msg"]}
        for err in exc.errors()
    ]
    return JSONResponse(
        status_code=422,
        content={"status": "error", "message": "Validation error", "errors": errors},
    )


@app.exception_handler(Exception)
async def unhandled_exception_handler(request: Request, exc: Exception):
    # Log internally, never leak details to the client.
    logger.exception("Unhandled error: %s", exc)
    return JSONResponse(
        status_code=500,
        content={"status": "error", "message": "Internal server error"},
    )


# ---------- Endpoints ----------
@app.get("/", tags=["Health"])
def root():
    return {"status": "success", "message": "Employee API Server is running. See /docs."}


@app.get("/employees", response_model=EmployeeListResponse, tags=["Employees"])
def get_all_employees():
    employees = database.get_all()
    return {"status": "success", "count": len(employees), "data": employees}


# NOTE: /search and /filter must be declared BEFORE /{employee_id},
# otherwise FastAPI would try to parse "search" as an integer ID.
@app.get("/employees/search", response_model=EmployeeListResponse, tags=["Employees"])
def search_employees(name: str = Query(..., min_length=1, description="Name (partial, case-insensitive)")):
    results = database.search_by_name(name)
    return {"status": "success", "count": len(results), "data": results}


@app.get("/employees/filter", response_model=EmployeeListResponse, tags=["Employees"])
def filter_employees(
    department: Optional[str] = None,
    role: Optional[str] = None,
    min_salary: Optional[float] = Query(None, ge=0),
    max_salary: Optional[float] = Query(None, ge=0),
):
    if min_salary is not None and max_salary is not None and min_salary > max_salary:
        raise HTTPException(status_code=400, detail="min_salary cannot be greater than max_salary")
    results = database.filter_employees(department, role, min_salary, max_salary)
    return {"status": "success", "count": len(results), "data": results}


@app.get("/employees/{employee_id}", response_model=EmployeeResponse, tags=["Employees"])
def get_employee(employee_id: int):
    employee = database.get_by_id(employee_id)
    if employee is None:
        raise HTTPException(status_code=404, detail=f"Employee with id {employee_id} not found")
    return {"status": "success", "data": employee}


@app.post(
    "/employees",
    response_model=EmployeeResponse,
    status_code=status.HTTP_201_CREATED,
    tags=["Employees"],
)
def add_employee(payload: EmployeeCreate):
    data = payload.model_dump()
    if database.email_exists(data["email"]):
        raise HTTPException(status_code=400, detail="An employee with this email already exists")
    employee = database.create(data)
    return {"status": "success", "message": "Employee created", "data": employee}


@app.put("/employees/{employee_id}", response_model=EmployeeResponse, tags=["Employees"])
def update_employee(employee_id: int, payload: EmployeeUpdate):
    data = payload.model_dump()
    if database.get_by_id(employee_id) is None:
        raise HTTPException(status_code=404, detail=f"Employee with id {employee_id} not found")
    if database.email_exists(data["email"], exclude_id=employee_id):
        raise HTTPException(status_code=400, detail="Another employee already uses this email")
    employee = database.update(employee_id, data)
    return {"status": "success", "message": "Employee updated", "data": employee}


@app.delete("/employees/{employee_id}", response_model=MessageResponse, tags=["Employees"])
def delete_employee(employee_id: int):
    if not database.delete(employee_id):
        raise HTTPException(status_code=404, detail=f"Employee with id {employee_id} not found")
    return {"status": "success", "message": f"Employee {employee_id} deleted"}
