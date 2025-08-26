num=int(input("enter a non negative integer :"))
if num<0:
    print("Enter a valid integer")
else:
    fact=1
    for i in range(1,num+1):
        fact*=i
    print ("factorial of",num,"=",fact)