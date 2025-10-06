import cmath 

def Quat(a, b, c):
    d = (b ** 2) - (4 * a * c)
    root1 = (-b + cmath.sqrt(d)) / (2 * a)
    root2 = (-b - cmath.sqrt(d)) / (2 * a)

    return root1, root2
a = 1
b = 5
c = 6
r1, r2 = Quat(a, b, c)

print("The roots is ;")
print("Root 1:", r1)
print("Root 2:", r2)
