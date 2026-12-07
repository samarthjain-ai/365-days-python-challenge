numbers = [10, 20, 10, 30, 20, 10, 40, 20, 30]

frequency = {}

for num in numbers:
    frequency[num] = frequency.get(num, 0) + 1

sorted_frequency = sorted(
    frequency.items(),
    key=lambda item: item[1],
    reverse=True
)

if len(sorted_frequency) >= 2:
    print("Second Most Frequent:", sorted_frequency[1][0])
    print("Occurrences:", sorted_frequency[1][1])
else:
    print("Second most frequent element does not exist")
