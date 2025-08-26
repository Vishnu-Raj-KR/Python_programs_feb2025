class person:
    def __init__(self):
        self.p_name=""
        self.p_age=""
        self.p_place=""
        self.mobile=""
    def person_input(self):
        self.p_name=input    ("enter the name          :")
        self.p_age=int(input ("enter the age           :"))
        self.p_place=input   ("enter the place          : ")
        self.mobile=int(input("enter the contact number:"))
    def person_details(self):
        print("Person's name         =",self.p_name)
        print("Person's age          =",self.p_age)
        print("Person's place        =",self.p_place)
        print("Person's  contact info=",self.p_place)
class company:
    def __init__(self):
        self.comp_name=""
        self.comp_location=""
        self.comp_mobile=""
    def company_input(self):
        self.comp_name=input("enter the company name:")
        self.comp_location=input("enter the company location:")
        self.comp_mobile=input("enter the company contact number:")
    def company_data(self):
        print("Company name       =",self.comp_name)
        print("Company location   =",self.comp_location)
        print("Company contact no.=",self.comp_mobile)
class employee(person,company):
    def __init__(self):
        self.emp_id=""
        self.emp_des=""
        self.emp_salary=""
    def employee_input(self):
        self.emp_id=int(input("enter employee id:"))
        self.emp_des=input("enter employee designation:")
        self.emp_salary=input("enter employee salary:")
    def employee_details(self):
        print("employee id          :",self.emp_id)
        print("employee designation :",self.emp_des)
        print("employee salary      :",self.emp_salary)
obj1=employee()
obj1.person_input()
obj1.company_input()
obj1.employee_input()
obj1.person_details()
obj1.company_data()
obj1.employee_details()