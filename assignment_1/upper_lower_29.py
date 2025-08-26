mystring=input("Enter the string:")
upper=0
lower=0
others=0
for i in mystring:
    if i.isupper():
        upper+=1
    elif i.islower():
        lower+=1
    else:
        others+=1
print("Upper cases",upper)
print("lower cases",lower)
print("Others",others)