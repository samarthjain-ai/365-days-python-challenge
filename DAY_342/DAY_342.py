text = "Python is an amazing programming language"

vowels = "aeiou"
count = 0

for char in text.lower():
    if char in vowels:
        count += 1

print("Original Text:", text)
print("Total Vowels:", count)
