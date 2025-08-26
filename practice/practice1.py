# for i in range(1,int(input())):
#     print((pow(10,i)//9)*i)
n=int(input("enter the number of rows :"))
for i in range (n):
    for j in range(i,n):
        print(j+1,end=" ")
    print()