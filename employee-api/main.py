from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI(title="Employee API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


class Employee(BaseModel):
    id: int
    name: str
    department: str
    position: str
    email: str


employees: dict[int, Employee] = {
    1: Employee(id=1, name="Koushik Kumar", department="AI Cloud", position="Intern", email="koushik@example.com"),
    2: Employee(id=2, name="Sadhvika Reddy", department="DevOps", position="Engineer", email="sadhvika@example.com"),
}
next_id = 3


@app.get("/")
def root():
    return {"message": "Employee API is running. Visit /docs for the interactive UI."}


@app.get("/employees")
def get_employees():
    return list(employees.values())


@app.get("/employees/{employee_id}")
def get_employee(employee_id: int):
    employee = employees.get(employee_id)
    if not employee:
        raise HTTPException(status_code=404, detail="Employee not found")
    return employee


@app.post("/employees", status_code=201)
def create_employee(employee: Employee):
    global next_id
    employee.id = next_id
    employees[next_id] = employee
    next_id += 1
    return employee


@app.put("/employees/{employee_id}")
def update_employee(employee_id: int, employee: Employee):
    if employee_id not in employees:
        raise HTTPException(status_code=404, detail="Employee not found")
    employee.id = employee_id
    employees[employee_id] = employee
    return employee


@app.delete("/employees/{employee_id}", status_code=204)
def delete_employee(employee_id: int):
    if employee_id not in employees:
        raise HTTPException(status_code=404, detail="Employee not found")
    del employees[employee_id]


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
