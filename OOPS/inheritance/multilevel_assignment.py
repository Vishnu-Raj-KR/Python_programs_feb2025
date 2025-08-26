class Company :
    def __init__(self):
        self.name=""
        self.location=""
        self.mobile=""
    def Company_input(self):
        self.name=     input("Enter the company name               :")
        self.location= input("Enter the company location            :")
        self.mobile=int(input("Enter the company contact number     :"))
    def Company_info(self):
        print("___COMPANY DETAILS ____")
        print("COMPANY NAME               :",self.name)
        print("COMPANY LOCATION           :",self.location)
        print("COMPANY CONTACT NUMBER     :",self.mobile)
class Department(Company):
    def __init__(self):
        super().__init__()
        self.id=""
        self.name=""
        self.manager_name=""
    def department_input(self):
        self.Company_input()
        self.id=int(input ("Enter the department id   :"))
        self.name=input        ("Enter the department name   :")
        self.manager_name=input("Enter the department manager name   :")
    def department_info(self):
        print("Department id  :",self.id)
        print("Department name  :",self.name)
        print("Department manager name  :",self.manager_name)
        self.Company_info()
class Employee(Department):
    def __init__(self):
        super().__init__()
        self.emp_id=""
        self.emp_name=""
        self.designation=""
        self.salary=""
        self.contact_number=""
    def Employee_input(self):
        self.department_input()
        self.emp_id=int(input("Enter the employee id        :"))
        self.emp_name=input("Enter the employee name    :")
        self.designation=input("Enter the employee designation    :")
        self.salary=int(input("Enter the employee salary    :"))
        self.contact_number=int(input("Enter the employee contact number    :"))
    def Employee_info(self):
        print("Employee id    :"  ,self.emp_id)
        print("Employee name  :",self.emp_name)
        print("Employee designation  :  ",self.designation)
        print("Employee salary   :",self.salary)
        print("Employee contact number    :",self.contact_number)
        self.department_info()

obj1 =Employee()
obj1.Employee_input()
obj1.Employee_info()


