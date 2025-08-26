import re
email=input("Enter your email id : ")
pattern = r'^[a-zA-Z0-9_.]+@[a-zA-Z]+\.[a-zA-Z]{2,3}$'

if re.match(pattern,email):
    print("Valid email ID")
else:
    print("Invalid email ID")