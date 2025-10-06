
a = int(input("Enter the amount: "))
den = [100, 50, 20, 10, 5, 2, 1]

print("Denominations:")
for i in den:
    count = a // i  
    if count > 0:
        print(count ,'*',i)
        a %= i  
