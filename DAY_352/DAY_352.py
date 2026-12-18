numbers = [100, 4, 200, 1, 3, 2, 5, 6, 7]

num_set = set(numbers)
longest = 0

for num in num_set:

    if num - 1 not in num_set:

        current_num = num
        current_length = 1

        while current_num + 1 in num_set:
            current_num += 1
            current_length += 1

        longest = max(longest, current_length)

print("Longest consecutive sequence:", longest)