n = 5 
for i in range(n):
    print(" " * i + "* " * (n - i))

for j in range(1, n + 1):
    print(" " * (n - j) + "* " * j)
