class Invalid(Exception):
    pass

def calculate(salary):
    if salary <= 0:
        raise Invalid("salary must be greater than Zero")

try:
    calculate(-1)
except Invalid as error:
    print(error)


    