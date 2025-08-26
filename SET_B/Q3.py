def calculate_length(n):
    length=0
    while(n!=0):
        length+=1
        n//=10
    return length
num=int(input("enter the number:"))
length=calculate_length(num)
print(length)
temp=num
sum=0
while num>0:
    rem=num%10
    sum=sum+(rem**length)
    num//=10
    length-=1
if temp==sum:
    print("disarium number")
else:
     print("not disarium number")

