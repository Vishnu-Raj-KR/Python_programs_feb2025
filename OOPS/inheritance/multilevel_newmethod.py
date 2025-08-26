class hospital:
    def __init__(self):
        self.hospital_name = ""
        self.location = ""
        self.contact_number = ""

    def hospital_input(self):
        self.hospital_name = input("Enter hospital name :")
        self.location = input("Enter hospital location :")
        self.contact_number = int(input("Enter hospital contact number :"))
    def hospital_info(self):
        print("hospital name :",self.hospital_name)
        print("hospital name :",self.location)
        print("hospital name :",self.contact_number)
class department(hospital):
    def __init__(self):
        self.dept_id = ""
        self.dept_name = ""
        self.dept_HOD = ""

    def department_input(self):
        self.hospital_input()
        self.dept_id = int(input("Enter department ID  :"))
        self.dept_name = input("Enter department name  :")
        self.dept_HOD = input("Enter department HOD name  :")

    def department_info(self):
        print("DEPARTMENT DETAILS")
        print("Department ID :", self.dept_id)
        print("Department name :", self.dept_name)
        print("Department HOD :", self.dept_HOD)
        self.hospital_info()
class patient(department):
    def __init__(self):
        super().__init__()
        self.patient_name = ""
        self.patient_age = ""
        self.illness = ""
        self.mobile = ""
        self.place = ""

    def patient_input(self):
        self.department_input()
        self.patient_name = input("Enter patient name     : ")
        self.patient_age = input("Enter patient age      : ")
        self.illness = input("Enter patient illness      : ")
        self.mobile = int(input("Enter patient mobile number : "))
        self.place = input("Enter patient place          : ")

    def patient_info(self):
        print("PATIENT DETAILS")
        print("Patients name :", self.patient_name)
        print("Patients age :", self.patient_age)
        print("Patients illness :", self.illness)
        print("Patients mobile number :", self.mobile)
        print("Patients place  :", self.place)
        self.department_info()

patient=patient()
patient.patient_input()
patient.patient_info()



