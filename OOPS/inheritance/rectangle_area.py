class Rectangle :
    def __init__(self):
        self.length=""
        self.breadth=""
    def rect_input(self):
        self.length=int(input("enter length="))
        self.breadth=int(input("enter breadth="))
    def rect_info(self):
        print("Area of Rectangle =",self.length*self.breadth)

obj=Rectangle()
obj.rect_input()
obj.rect_info()