# example for protected access modifiers
class Employee:
    def __init__(self,name,company,salary):
        self._name=name
        self._company=company
        self._salary=salary
    # here on top name starts with single underscore so it is protected access
    def _display_employee(self):
        # _display_employee is calledprotected member function
        print("company :",self._company)
        print("salary  :",self._salary)
class Myclass(Employee):
    def __init__(self,name,company,salary):
        # calling directly from Employee
        Employee.__init__(self,name,company,salary)
    def display_data(self):
        print("**EMPLOYEE DETAILS**")
        print("Name    :",self._name)
        self._display_employee()
obj=Myclass("sujith","asus",40000)
obj.display_data()