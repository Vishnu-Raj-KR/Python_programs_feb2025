num = int(input("Enter a number: "))
sum_digits = 0
product_digits = 1

# Go through each digit
for digit in str(num):
    digit = int(digit)
    sum_digits += digit
    product_digits *= digit

# Check spy condition
if sum_digits == product_digits:
    print("Spy Number")
else:
    print("Not a Spy Number")