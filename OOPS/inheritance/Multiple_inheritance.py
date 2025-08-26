class A:
    def function_1(self):
        print("Inside function one")
class B:
    def function_2(self):
        print("inside function two")
class C(A,B):
    def function_3(self):
        print("inside function 3")
obj1= C()
obj1.function_1()
obj1.function_2()
obj1.function_3()