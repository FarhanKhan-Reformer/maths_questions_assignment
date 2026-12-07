# Gravitational Force:
# Write a Python program to calculate the gravitational force between two objects. Use
# the formula

# F = G
# m1 ∗ m2
# r
# 2

# m1, m2 are the masses of the objects
# r = distance between the centers of the objects
# Take m1, m2 and r as inputs from the user.
m1=float(input("enter the value of m1:"))
m2=float(input("enter the value of m2:"))
r=float(input("enter the value of radius:"))
G=(m1*m2) /r**2
print('the value of gravitation force',G)