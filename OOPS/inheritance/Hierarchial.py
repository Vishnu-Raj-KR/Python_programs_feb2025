class A:
    def function_A(self):
        print("inside function A")
class B(A):
    def function_B(self):
        print("Inside function B")
class C(A):
    def function_C(self):
        print("Inside function C")
class D(A):
    def function_D(self):
      print("inside function D")
obj1=A()
obj1.function_A()
