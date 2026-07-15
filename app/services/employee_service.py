from app.database.elasticsearch import es
from app.config import EMPLOYEE_INDEX
from app.models.employee import Employee

def create_employee(employee: Employee):
    response = es.index(index=EMPLOYEE_INDEX, id=employee.id, document=employee.model_dump())
    return response

def get_employees():
    response = es.search(index=EMPLOYEE_INDEX, query={"match_all": {}})
    employees = []
    for employee in response["hits"]["hits"]:
        employees.append(employee["_source"])
    return employees

def get_employee_by_id(employee_id: int):
        response = es.get(
            index=EMPLOYEE_INDEX,
            id=employee_id
        )
        return response["_source"]

def update_employee(employee_id:int, employee: Employee):
    response = es.update(
        index=EMPLOYEE_INDEX,
        id=employee_id,
        doc=employee.model_dump()
    )
    return response

def delete_employee(employee_id:int):
    response = es.delete(
        index=EMPLOYEE_INDEX,
        id=employee_id
    )
    return response    

def delete_all_employees():
    response = es.delete_by_query(
        index=EMPLOYEE_INDEX,
        query={"match_all": {}}
    )
    return response