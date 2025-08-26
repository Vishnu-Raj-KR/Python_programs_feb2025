class Circle:
    pi=3.1416
    def __init__(self,radius):
        self.radius=radius
    def area(self):
        return Circle.pi*self.radius*self.radius
    def perimeter(self):
        return  2* Circle.pi * self.radius

r= int(input("Enter radius of circle :"))
Circle=Circle(r)
print("Area of circle:",Circle.area())
print("perimeter of circle:",Circle.perimeter())