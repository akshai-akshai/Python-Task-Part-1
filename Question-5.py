def evaluate_polynomial(coeffs, x):
    result = 0
    power = len(coeffs) - 1  

    for i in coeffs:
        result += i * (x ** power)
        power -= 1
    return result

coefficients = [3, 2, 1, 5]  
x_value = 3
print("(",x_value,")","=", evaluate_polynomial(coefficients, x_value))
