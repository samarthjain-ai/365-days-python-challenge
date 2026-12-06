import string

text = "Python is amazing and Python is powerful"

text = text.lower().translate(
    str.maketrans("", "", string.punctuation)
)

words = text.split()

word_count = {}

for word in words:
    if word in word_count:
        word_count[word] += 1
    else:
        word_count[word] = 1

print("Word Frequency Report")

for word, count in word_count.items():
    print(word, ":", count)

most_common = max(word_count, key=word_count.get)

print("\nMost Common Word:", most_common)
print("Occurrences:", word_count[most_common])
