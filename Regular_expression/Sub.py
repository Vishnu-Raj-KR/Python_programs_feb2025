import re
mystring="Introduction to Python Programming."
x= re.sub(" ","_",mystring)
print(x)

import re
mystring="Introduction to Python Programming."
x= re.sub("Introduction","Welcome",mystring)
print(x)

# here we are substituting ;first which is to be ;then with which we want to replace;then name mystring,then the output will be printed