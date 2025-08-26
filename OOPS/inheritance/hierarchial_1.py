class vehicle:
    def __init__(self):

        self.registration_no=""
        self.year_of_production=""
        self.city=""
    def vehicle_input(self):
        self.registration_no =  input("enter the registeration number :")
        self.year_of_production=input("enter the year of production :")
        self.city=            input("enter the city :")
    def vehicle_details(self):
        print("Registration number:",self.registration_no)
        print("Registration year:",self.year_of_production)
        print("Registration city:",self.city)

class bike(vehicle):
    def __init__(self):
        self.colour=""
        self.company=""
        self.milege=""
        self.max_speed=""
    def bike_input(self):
        self.colour=input   ("enter the bike colour :")
        self.company=input  ("enter the bike company :")
        self.milege=input   ("enter the bike milege :")
        self.max_speed=input("enter the bike max speed  :")
    def bike_details(self):
        print("Bike colour=",self.colour)
        print("Bike company=",self.company)
        print("Bike milege=",self.milege)
        print("Bike max speed=",self.max_speed)
class car(vehicle):
    def __init__(self):
        self.car_colour=""
        self.car_company=""
        self.car_mileage=""
        self.car_maxspeed=""
    def car_input(self):
        self.car_colour=input("enter the car colour   :")
        self.car_company=input("enter the car company :")
        self.car_mileage=input("enter the car mileage :")
        self.car_maxspeed=input("enter the car max speed :")
    def car_details(self):
        print("***  CAR DETAILS ***")
        print("Car colour =",self.car_colour)
        print("Car company =",self.car_company)
        print("Car mileage =",self.car_mileage)
        print("Car max speed =",self.car_maxspeed)
class Bus(vehicle):
    def __init__(self):
        self.bus_route=""
        self.bus_capacity=""
        self.bus_colour=""
    def bus_input(self):
        self.bus_route=input(("enter the bus route  :"))
        self.bus_capacity=input(("enter the bus capacity :"))
        self.bus_colour=input(("enter the bus colour  :"))
    def bus_details(self):
        print("*** BUS DETAILS ***")
        print("Bus route :",self.bus_route)
        print("Bus capacity :",self.bus_capacity)
        print("Bus colour :",self.bus_colour)
vehicle_type=input("enter the vehicle type(Car,Bike,Bus) :").strip().lower()
if vehicle_type=="car":
    obj=car()
    obj.vehicle_input()
    obj.car_input()
    obj.vehicle_details()
    obj.car_details()
elif vehicle_type=="bike":
    obj1=bike()
    obj1.vehicle_input()
    obj1.bike_input()
    obj1.vehicle_details()
    obj1.bike_details()
elif vehicle_type=="bus":
    obj2=Bus()
    obj2.vehicle_input()
    obj2.bus_input()
    obj2.vehicle_details()
    obj2.bus_details()
else:
    print("enter valid vehicle type(car,bike,bus) ...")




