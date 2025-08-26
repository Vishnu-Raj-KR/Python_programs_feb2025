# handling an error
try:
    x=int(input("Enter the first number:"))
    y=int(input("Enter the second number:"))
    print(x/y)
except ZeroDivisionError:
    print("There is an error occured, division by zero")
except ValueError:
    print("Please check the value..")