def max_number(a,b,c):
    if a>=b and a>=c:
        return  a
    elif b>=a and b>=c:
        return  b
    else :
        return c

x=int(input("Enter the first number"))
y=int(input("Enter the second number"))
z=int(input("Enter the third number"))
print("max of three numbers=",max_number(x,y,z))