class Teacher:
    def __init__(self):
        self.Teacher_name=""
        self.Subject=""
    def function1(self):
        self.Teacher_name=input("Enter teacher name : ")
        self.Subject=input("Enter teacher subject   : ")
    def display_data(self):
        print("Teachers name   :",self.Teacher_name)
        print("Teachers subject   :",self.Subject)
class Student:
    def __init__(self):
        self.Student_name=""
        self.Course=""
    def function2(self):
        self.Student_name= input("Emter student name :")
        self.Course= input("Emter student course :")
    def display_data(self):
        print("Students name   :",self.Student_name)
        print("Students course   :",self.Course)

Teacher=Teacher()
Teacher.function1()
Teacher.display_data()

Student=Student()
Student.function2()
Student.display_data()
# here display_data same but different class so polymorphism

