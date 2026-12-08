# Write a Python program to calculate the amount of heat transferred. Use the formula:

# Q = mc (∆T)

# where:
# Q= heat transfer
# m = mass
# c = specific heat capacity
# ΔT
# Take m, c, T as inputs from the user.

m = float(input("Enter mass in kg: "))
c = float(input("Enter specific heat capacity in J/kg°C: "))

initial_temp = float(input("Enter initial temperature in °C: "))
final_temp = float(input("Enter final temperature in °C: "))

delta_t = final_temp - initial_temp

q = m * c * delta_t

print("Heat transferred is:", round(q, 2), "Joules")
