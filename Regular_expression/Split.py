import  re
mystring = "Introduction to RE in python"
x= re.split("to",mystring)
print(x)

# here the space present will be split so a list is formed with splitting each word
# if not present same string will be shown in list.