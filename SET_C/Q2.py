s = input("Enter first string: ")
t = input("Enter second string: ")

# Sort both strings and compare
if sorted(s) == sorted(t):
    print("True")
else:
    print("False")