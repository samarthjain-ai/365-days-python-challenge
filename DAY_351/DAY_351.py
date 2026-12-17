numbers = [12, 45, 23, 67, 34, 89, 10]

largest = numbers[0]

for number in numbers:
    if number > largest:
        largest = number

print("Largest number:", largest)