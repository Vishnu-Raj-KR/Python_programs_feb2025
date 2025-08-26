class company :
    def __init__(self):
        self.company_name=""
        self.location=""
        self.email=""
        self.mobile=""
    def company_data(self):
        print("***PLEASE ENTER COMPANY DETAILS***")
        self.company_name=input("Enter company name:")
        self.location=input("Enter company location:")
        self.email=input("Enter company Email id:")
        self.mobile=input("Enter company contact number:")
    def display_company_data(self):
        print("***COMPANY DETAILS***")
        print("company name :",self.company_name)
        print("company location :",self.location)
        print("company email :",self.email)
        print("company mobile :",self.mobile)
class employee(company):
    def __init__(self):
        self.employee_name=""
        self.designation=""
        self.emailid=""
        self.salary=""
    def employee_data(self):
        print("*** PLEASE ENTER THE DETAILS OF EMPLOYEE***")
        self.employee_name=input("enter employee name:")
        self.designation=input("enter employee name:")
        self.emailid=input("enter employee name:")
        self.salary=int(input("enter employee name:"))
    def display_employee(self):

        print("EMPLOYEE NAME :",self.employee_name)
        print("DESIGNATION :",self.designation)
        print("EMAIL ADRESS :",self.emailid)
        print("SALARY :",self.salary)
obj=employee()
obj.company_data()
obj.employee_data()

obj.display_company_data()
obj.display_employee()
