def my_list(sum_list):
    sum=0
    for x in sum_list:
        sum=sum+x
    return sum

length=int(input("Enter the length of list :"))
new_list=[]
for k in range(length):
    temp=int(input("enter list item :"))
    new_list.append(temp)

total=my_list(new_list)
print("sum of elements of array :",total)