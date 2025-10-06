n = 4
size = 2 * n - 1

for i in range(1, size + 1):
    for j in range(1, size + 1):
        
        top = i
        left = j
        right = size - j + 1
        bottom = size - i + 1
        min_dist = min(top, left, right, bottom)

        print(n - min_dist + 1, end="")
    print()
