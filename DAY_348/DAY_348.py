languages = ["Python", "Java", "Python", "C++", "Java", "Python"]

count = {}

for language in languages:
    if language in count:
        count[language] += 1
    else:
        count[language] = 1

print(count)