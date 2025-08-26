class employee:
    def __init__(self,id,name,age,place,company,salary):
        self.emp_id=id
        self.emp_name=name
        self.emp_age=age
        self.emp_location=place
        self.emp_salary=salary
        self.emp_company=company
    def display_employee(self):
        print("employee id    :",self.emp_id)
        print("employee name  :",self.emp_name)
        print("employee  age  :",self.emp_age)
        print("location       :",self.emp_location)
        print("company        :",self.emp_company)
        print("employee salary :",self.emp_salary)
obj1=employee(12,"arun",23,"kochi","luminar",18000)
obj1.display_employee()