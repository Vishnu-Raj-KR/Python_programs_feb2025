num=int(input("Enter the number :"))
temp=num
sum=0
while num>0:
    rem=num%10
    sum+=rem**3
    num//=10
if temp==sum:
    print("Armstrong Number")
else:
    print("Not an Armstrong number")