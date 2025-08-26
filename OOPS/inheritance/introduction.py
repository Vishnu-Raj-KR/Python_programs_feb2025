class myclass:
    def function1(self):
        print("Inside myclass")
    def function2(self):
        print("Inside function2")
class newclass(myclass):
    def newfunction(self):
        print("Inheritance in Python")

obj1=newclass()
obj1.function1()
obj1.function2()
obj1.newfunction()
