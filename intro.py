num=int(input("enter the number :"))
sum=0
temp=num
while num>0:
    rem=num%10
    sum=sum+rem
    num//=10
if temp%sum==0:
    print("Harshad number")
else:
    print("Not a Harshad number")