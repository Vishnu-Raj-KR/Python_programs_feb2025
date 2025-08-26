result=[]
for num in range(1000,3000):
    digits=str(num)
    if all(int(d)%2==0 for d in digits):
        result.append(digits)
print(','.join(result))