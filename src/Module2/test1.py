from dataclasses import dataclass

@dataclass
class Employee:

    employee_id: int
    employee_name: str
    department: str


employee = Employee("Rakesh","Dev",100)

print(employee)
print(employee.employee_name)
