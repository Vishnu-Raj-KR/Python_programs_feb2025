ignore_word=["and","the","of"]
phrase=input("Enter the Phrase :")
abbreviation=""
words=phrase.split()
for word in words :
    if word.lower() not in ignore_word :
        abbreviation+=word[0].upper()

print("Abreviation :",abbreviation)
