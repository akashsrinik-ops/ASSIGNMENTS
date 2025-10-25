#Counting the number of vowels and consonants in a string

text=input("Enter the text:")

vowels="AEIOUaeiou"
vowel_count=0
consonant_count=0

for i in text:
    if i in vowels:
        vowel_count=vowel_count+1

    else:
        consonant_count=consonant_count+1

print("Number of vowels:",vowel_count)
print("Number of consonants:",consonant_count)


