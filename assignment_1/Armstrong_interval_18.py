x=int(input("Enter the first limit:"))
y=int(input("Enter the second limit:"))
for num in range(x,y+1):
    temp=num
    sum=0
    while num>0:
         rem=num%10
         sum=sum+rem**3
         num//=10
    if temp==sum:
        print(temp)