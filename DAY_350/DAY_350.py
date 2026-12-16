text = "Python makes problem solving fun"

vowels = "aeiou"
count = 0

for char in text.lower():
    if char in vowels:
        count += 1

print("Total vowels:", count)