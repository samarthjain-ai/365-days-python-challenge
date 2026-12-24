n = 5

for i in range(1, 2 * n, 2):
    print(" " * ((n * 2 - 1 - i) // 2) + "*" * i)

for i in range(2 * n - 3, 0, -2):
    print(" " * ((n * 2 - 1 - i) // 2) + "*" * i)