def is_automorphic(num):
    square = num * num
    return str(square).endswith(str(num))

# Sample Call
number = 5
if is_automorphic(number):
    print(f"{number} is an Automorphic number.")
else:
    print(f"{number} is NOT an Automorphic number.")