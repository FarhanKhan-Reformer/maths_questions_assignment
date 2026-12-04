#Compound Interest:
# Write a Python program to calculate compound interest. Use the formula:

# r
# n
# n-t

# Where:
# A= total amount
# P = principal amount
# r = annual interest rate (decimal)
# n = number of times interest is compounded per year
# t = time in years
# Take P, r, n, and t as inputs from the user.
p = float(input("enter your principal amount:"))
r= float(input("enter your annual inerest rate:"))
n = int(input("enter number of times interst is compounded per year:"))
t= float(input("enter times in year:"))
a= p * ((1+r/n))**n-t
print ("your compound interst is :", a)