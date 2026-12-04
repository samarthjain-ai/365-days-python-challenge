numbers = [12, 45, 23, 67, 45, 89, 67]

unique_numbers = list(set(numbers))

unique_numbers.sort(reverse=True)

if len(unique_numbers) >= 2:
    print("Second Largest:", unique_numbers[1])
else:
    print("Second largest number does not exist")