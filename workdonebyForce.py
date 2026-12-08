# Write a Python program to calculate the work done by a force. Use the formula:

# where:
# W = work done
# f= force
# d = distance
# theta = angle between force and direction of movement (in degrees)
# Take f, d, and θ as inputs from the user.

import math

f = float(input("Enter the force in Newtons: "))
d = float(input("Enter the distance in metres: "))
theta = float(input("Enter the angle in degrees: "))

w = f * d * math.cos(math.radians(theta))

print("The work done is:", w)
