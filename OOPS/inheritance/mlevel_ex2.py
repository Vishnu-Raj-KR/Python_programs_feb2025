class college:
    def __init__(self):
        self.college_name=""
        self.location=""
        self.mobile=""
        self.adress=""
        self.pin=""
    def college_data(self):
        print("Enter these details")
        self.college_name=input("enter the college name      :")
        self.location=input("enter the college location      :")
        self.mobile=int(input("enter the college contact number  :"))
        self.adress=input("enter the college adress          :")
        self.pin=int(input("enter the college pincode            :"))
    def college_details(self):
        print("***COMPANY DETAILS")
        print("college name  :",self.college_name)
        print("college location  :",self.location)
        print("company mobile  :",self.mobile)
        print("company adress  :",self.adress)
        print("college pincode  :",self.pin)

class Department(college):
    def __init__(self):
        self.Dept_id=""
        self.Dept_name=""
        self.HOD=""
    def Department_data(self):
        print("Enter department data")
        self.Dept_id=int(input("enter the department id  :"))
        self.Dept_name=input("enter the department name  :")
        self.HOD=input("enter HOD  name  :")
    def Department_details(self):
        print("***DEPARTMENT DETAILS***")
        print("Department ID  :",self.Dept_id)
        print("Department Name  :",self.Dept_name)
        print("Department HOD  :",self.HOD)

class student(Department):
    def __init__(self):
        self.student_id=""
        self.student_name=""
        self.age=""
        self.place=""
        self.course=""
        self.mobile_number=""
        self.mail_id=""
    def student_data(self):
        print("Enter student details")
        self.student_id=int(input("Enter the students ID                :"))
        self.student_name=input("Enter the students name             :")
        self.age=input("Enter the students age                       :")
        self.place=input("Enter the students place                   :")
        self.course=input("Enter the students course                 :")
        self.mobile_number=int(input("Enter the students contact number  :"))
        self.mail_id=input("Enter the students mail id               :")
    def student_details(self):
        print("***Student details***")
        print("Students id  :",self.student_id)
        print("Students name  :",self.student_name)
        print("Students age  :",self.age)
        print("Students place  :",self.place)
        print("Students course  :",self.course)
        print("Students mobile number  :",self.mobile_number)
        print("Students mail id   :",self.mail_id)
obj1=student()
obj1.college_data()
obj1.Department_data()
obj1.student_data()
obj1.college_details()
obj1.Department_details()
obj1.student_details()
