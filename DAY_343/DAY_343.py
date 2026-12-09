def longest_unique_substring(text):

    char_index = {}

    left = 0
    max_length = 0
    longest_substring = ""

    for right in range(len(text)):

        char = text[right]

        if char in char_index and char_index[char] >= left:
            left = char_index[char] + 1

        char_index[char] = right

        current_length = right - left + 1

        if current_length > max_length:
            max_length = current_length
            longest_substring = text[left:right + 1]

    return longest_substring, max_length


text = input("Enter a string: ")

substring, length = longest_unique_substring(text)

print("Longest Substring:", substring)
print("Length:", length)
