import math


def hypotenuse(x, y):
    c = (x**2+y**2)**.5
    return c
x = float(input("Enter the first leg length:"))
y = float(input("Enter the second leg length:"))


hypotenuse = hypotenuse(x, y)
print(f"The hypotenuse is: {hypotenuse:.2f}")