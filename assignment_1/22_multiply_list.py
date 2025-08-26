def multiply_list(n):
    product=1
    for num in n:
        product*=num
    return product
num=[1,2,3,4,5]
print(multiply_list(num))