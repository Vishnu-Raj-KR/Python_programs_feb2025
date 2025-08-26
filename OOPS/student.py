class student:
    def __init__(self,name,age,course,place,mobile):
        self.student_name=name
        self.age=age
        self.course_name=course
        self.location=place
        self.contact=mobile
    def student_details(self):
        print("* * *  STUDENT DETAILS  * * *")
        print("student name:",self.student_name)
        print("student age:",self.age)
        print("course name:",self.course_name)
        print("location:",self.location)
        print("mobile number:",self.contact)
obj1=student("athira",25,"python","kochi",6979060060)
obj1.student_details()

obj2=student("amal",22,"mern","kochi",45566678)
obj2.student_details()