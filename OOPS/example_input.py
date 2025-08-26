class democlass:
    def __init__(self):
        self.name=""
        self.place=""
        self.course=""
        self.mobile=""
    def person_data(self):
        print("...Please enter the following details...")
        self.name=input("Enter your name             :")
        self.place=input("Enter your place           :")
        self.course=input("Enter your course         :")
        self.mobile=int(input("Enter your mobile number   :"))
    def display_details(self):
        print("***PERSONS DETAILS***")
        print("Name    :",self.name)
        print("Place    :",self.place)
        print("Course    :",self.course)
        print("mobile    :",self.mobile)
obj1=democlass()
obj1.person_data()
obj1.display_details()

obj2=democlass()
obj2.person_data()
obj2.display_details()
