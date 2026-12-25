n = 5

for i in list(range(n, 0, -1)) + list(range(2, n + 1)):
    if i == 1:
        print(" " * (n - i) + "*")
    else:
        print(" " * (n - i) + "*" + " " * (2 * i - 3) + "*")