from fastapi import APIRouter

from app.models.employee import Employee,EmployeeUpdate
from app.services.employee_service import (
    create_employee,
    get_employees,
    get_employee_by_id,
    update_employee,
    delete_employee,
    delete_all_employees
)

router = APIRouter()


@router.post("/employees")
def add_employee(employee: Employee):
    response = create_employee(employee)
    return {
        "message": "Employee created successfully",
        "response": response
    }


@router.get("/employees")
def get_all_employees():
    return get_employees()


@router.get("/employees/{employee_id}")
def get_employee(employee_id: int):
    return get_employee_by_id(employee_id)

@router.patch("/employees/{employee_id}")
def update_employee_details(employee_id: int, employee: EmployeeUpdate):
    response = update_employee(employee_id, employee)
    return {
        "message": "Employee updated successfully",
        "response": response
    }

@router.delete("/employees/{employee_id}")
def delete_employee_details(employee_id: int):
    response = delete_employee(employee_id)
    return {
        "message": "Employee deleted successfully",
        "response": response
    }

@router.delete("/employees")
def delete_all_employees_details():
    response = delete_all_employees()
    return {
        "message": "All employees deleted successfully",
        "response": response
    }