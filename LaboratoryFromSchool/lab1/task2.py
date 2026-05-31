a = 10
b = 5
r = 8
pi = 3.14

def rectangle_area(length, width):
    return round(length * width, 2)

def pitagoras(a, b):
    return round((a**2 + b**2)**0.5, 2)

def circle_area(radius):
    return round(pi * radius**2, 2)

print("Area of rectangle:", rectangle_area(a, b))
print("Hypotenuse of right triangle:", pitagoras(a, b))
print("Area of circle:", circle_area(r))