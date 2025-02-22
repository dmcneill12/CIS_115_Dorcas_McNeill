import math
def angle(x, y):
    
    radians = math.atan2(y, x)
    degrees = (radians * 180) / math.pi
    return degrees

x = float(input("Enter length of first leg: "))
y = float(input("Enter length of second leg: "))


theta = angle(x, y)
print(f"The angle θ in degrees is: {theta:.2f}")