import re
# mystring= "Introduction to regular expression in python ,lets go to findall"
# x=re.findall("to",mystring)
# print(x)
# Returns a list containing all matches
# if not returns empty list
mystring="Hello,my number is 9876543210"
number=re.findall("\d",mystring)
print(number)

space=re.findall("\s",mystring)
print(space)
print("Number of blank spaces :",len(space))
