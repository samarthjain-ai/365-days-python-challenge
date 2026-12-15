numbers = [30, 30, 20, 10, 10]

largest=numbers[0]
second_largest=numbers[0]

for number in numbers:
    if number>largest:
        second_largest=largest
        largest=number
    elif largest > number > second_largest:
        second_largest = number

print(second_largest)