array1=[1,2,34,4,5,15]
n=len(array1)
max=array1[0]
for i in range(n):
    if array1[i]<max:
        max=array1[i]
print(max)