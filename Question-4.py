def armstrong(num):
    digits = str(num)
    power = len(digits)

    total = 0
    for i in digits:
        total += int(i) ** power
    return total == num


def armstrong_numbers(start, end):
    armstrong_list = []
    for j in range(start, end + 1):
        if armstrong(j):
            armstrong_list.append(j)
    return armstrong_list



print("Armstrong numbers between 1 and 1000 are:")
print(armstrong_numbers(1, 1000))
