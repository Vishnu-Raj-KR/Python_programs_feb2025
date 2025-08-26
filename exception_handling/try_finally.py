try:
    x= int(input("Enter first number:"))
    y= int(input("Enter second number:"))
    print(x/y)
except:
    print("Error occured..")
finally:
    print(" Division completed")