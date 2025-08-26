numbers = [1, 1, 3, 4]

# Step 2: Find repeated number
for num in numbers:
    if numbers.count(num) > 1:
        repeated = num
        break

# Step 3: Find missing number
for i in range(min(numbers), max(numbers) + 1):
    if i not in numbers:
        missing = i
        break

# Step 4: Show result
print("Repeated number:", repeated)
print("Missing number:", missing)
print("Sum:", repeated + missing)
