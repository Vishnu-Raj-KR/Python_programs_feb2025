# List of small words to ignore
ignore_words = ["and", "the", "of"]

# Input phrase
phrase = input("Enter a phrase: ")

# Convert to abbreviation
abbreviation = ""

# Split the phrase into words
words = phrase.split()

for word in words:
    # Convert to lowercase and check if it's not a small word
    if word.lower() not in ignore_words:
        abbreviation += word[0].upper()  # Add first letter in uppercase

# Output the result
print("Abbreviation:", abbreviation)