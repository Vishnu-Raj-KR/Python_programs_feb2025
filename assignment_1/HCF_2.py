def calculate_hcf(x,y):
    if x<y:
        shorter=x
    else:
        shorter=y
    for i in range(1,shorter+1):
        hcf=i
    return hcf
num1=int(input("Enter first number: "))
num2=int(input("Enter second number: "))
print("HCF=",calculate_hcf(num1,num2))