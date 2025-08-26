import re
mystring= "Introduction to python .lets go to the topic"
x=re.search("to",mystring)
print(x)
# here only first occurence in the string is shown as match found and index value is shown as span .
# if not found output will be none.