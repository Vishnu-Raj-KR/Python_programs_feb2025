num=int(input("Enter the number: "))
temp=num
sum=0
while num>0:
    rem=num%10
    sum+=rem
    num//=10
if temp%sum==0:
    print("Harshad number")
else:
    print("not an Harshad number")