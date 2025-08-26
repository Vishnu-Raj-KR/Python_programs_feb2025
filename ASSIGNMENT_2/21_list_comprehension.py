def squares(n):
    return [x**2 for x in range(1,n+1)]
num=int(input("enter a number  :"))
print(("List of squares :",squares(num)))