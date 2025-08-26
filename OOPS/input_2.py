# patient: id,name,age,place,contact number
class patient:
    def __init__(self):
        self.id=""
        self.name=""
        self.age=""
        self.place=""
        self.mobile=""
    def input_data(self):
        print("Enter these details..")
        self.id=int(input("Enter patients id        : "))
        self.name=(input("Enter patients name    : "))
        self.age=int(input("Enter patients age       : "))
        self.place=(input("Enter patients place        : "))
        self.mobile=int(input("Enter patients mobile        : "))
    def display_input(self):
        print("***PATIENTS DETAILS")
        print("ID  :",self.id)
        print("NAME :",self.name)
        print("AGE :",self.age)
        print("PLACE :",self.place)
        print("MOBILE NUMBER :",self.mobile)
obj1=patient()
obj1.input_data()
obj1.display_input()