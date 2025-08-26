# Function to check if all digits are even
def all_even_digits(n):
    return all(int(digit) % 2 == 0 for digit in str(n))

# Generate list of numbers from 1000 to 3000 with all even digits
even_digit_numbers = [str(num) for num in range(1000, 3001) if all_even_digits(num)]

# Print as comma-separated sequence
print(', '.join(even_digit_numbers))