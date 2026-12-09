import math

welcome_banner = """
 Welcome to the Python Geometry Assistant!
 Let's do some math!
"""
print(welcome_banner)

pi = math.pi
print("Let's calculate the perimeter and area of a circle first!")
radius = float(input("Radius of the circle: "))
circle_perimeter = 2 * pi * radius
print(f"Circle perimeter: {round(circle_perimeter, 2)}")

circle_area = pi * radius * radius
print(f"Circle area: {round(circle_area, 2)}")

print("Let's find the area of a right triangle next!")
leg1 = float(input("Length of leg 1: "))
leg2 = float(input("Length of leg 2: "))
triangle_area = (leg1 * leg2) / 2
print(f"Triangle area: {round(triangle_area, 2)}")
hypotenuse = ((leg1 ** 2) + (leg2 ** 2)) ** 0.5
print(f"Hypotenuse length: {round(hypotenuse, 2)}")

print("Let's find the area and perimeter of a rectangle next!")
side1 = float(input("Length of side 1: "))
side2 = float(input("Length of side 2: "))
rectangle_area = (side1 * side2)
rectangle_perimeter = (side1 * 2 + side2 * 2)
print(f"Rectangle area: {round(rectangle_area, 2)}")
print(f"Rectangle perimeter: {round(rectangle_perimeter, 2)}")
