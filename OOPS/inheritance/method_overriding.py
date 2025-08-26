class Animal:
    def function1(self):
        print(("inside class Animal"))
    def myfunction(self):
        print("Animal makes sound...!")

class Dog(Animal):
    def function2(self):
        print("inside class dog")
    def myfunction(self):
        print("Dog barks...!")

obj1=Animal()
obj1.function1()
obj1.myfunction()

obj2=Dog()
obj2.function2()
obj2.myfunction()

# here myfunction() is both present in child and parent class so it overrides and child class will be printed