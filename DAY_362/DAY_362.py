def first_unique_char(text):
    for char in text:
        if text.count(char) == 1:
            return char
    return None


word = "swiss"
print(first_unique_char(word))