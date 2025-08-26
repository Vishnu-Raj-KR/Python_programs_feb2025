num = int(input("Enter a number: "))
square = num * num

# Check if the square ends with the number
if str(square).endswith(str(num)):
    print("It's an Automorphic number.")
else:
    print("It's not an Automorphic number.")