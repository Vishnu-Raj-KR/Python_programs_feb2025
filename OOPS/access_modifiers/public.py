# example for public access modifiers in encapsulation
class Student:
    def __init__(self,name,age,place,course):
        self.name=name
        self.age=age
        self.place=place
        self.course=course
    def display_data(self):
        print("***STUDENTS DETAILS***")
        print("student name    :",self.name)
        print("student age     :",self.age)
        print("student place   :",self.place)
        print("student course  :",self.course)
obj=Student("amal",23,"kochi","MERN")
obj.display_data()