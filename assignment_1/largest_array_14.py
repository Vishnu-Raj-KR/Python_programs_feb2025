array1=[1,15,20,4,88]
n=len(array1)
max=array1[0]
for i in range(n):
    if array1[i]>max:
        max=array1[i]
print(max)
