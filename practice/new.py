a=int(input("enter first interval"))
b=int(input("enter second interval"))
for num in range(a,b+1):
    temp=num
    sum=0
    while num>0:
      digit=num%10
      sum=sum+digit**3
      num=num//10
    if temp==sum:
       print(temp)
