import math

# Function to calculate circumference
def calculate_circumference(radius):
    circumference = 2 * math.pi * radius
    return circumference

# Example usage
r = float(input("Enter the radius of the circle: "))
result = calculate_circumference(r)

print("The circumference of the circle is:", result)
