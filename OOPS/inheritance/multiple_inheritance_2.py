class person:
    def __init__(self):
        self.p_name=""
        self.p_age=""
        self.p_place=""
        self.p_mobile=""
    def person_input(self):
        self.p_name=input  ("Enter the name          :")
        self.p_age=int(input   ("Enter the age           :"))
        self.p_place=input ("Enter the place         :")
        self.p_mobile=int(input("Enter the mobile  number:"))
    def person_details(self):
        print("Persons name           :",self.p_name)

        print("Persons age            :",self.p_age)
        print("Persons place          :",self.p_place)
        print("Persons contact number :",self.p_mobile)
class company:
    def __init__(self):
        self.comp_name=""
        self.comp_location=""
        self.comp_number=""
    def company_input(self):
        self.comp_name=input("Enter company name :")
        self.comp_location=input("Enter company location :")
        self.comp_number=int(input("Enter company contact info :"))
    def company_details(self):
        print("company name",self.comp_name)
        print("company location",self.comp_location)
        print("company number",self.comp_number)
class Employee(person,company):
    def __init__(self):
        self.emp_id=""
        self.emp_designation=""
        self.emp_salary=""
    def employee_input(self):
        self.emp_id=int(input("enter employee id  :"))
        self.emp_designation=input("enter employee designation :")
        self.emp_salary=int(input("enter the salary :"))
    def employee_details(self):
        print("Employee ID",self.emp_id)
        print("Employee designation",self.emp_designation)
        print("Employee salary",self.emp_salary)
obj1=Employee()
obj1.person_input()
obj1.company_input()
obj1.employee_input()

obj1.person_details()
obj1.company_details()
obj1.employee_details()