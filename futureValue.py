# Write a Python program to calculate the future value of an investment. Use the formula:

# FV = PV(1 + r)
# ௧

# where:
# o FV= future value
# o PV= present value
# o r= annual interest rate (as a decimal)
# o t= time in years
# Take PV, r, and t as inputs from the user.
pv=float(input("enter the present value:"))
r=float(input("enter the annual interest rate:"))
t=float(input("enter the value of time in years:"))
r = r/100
fv = pv * (1 + r)**t
print ("the futre value is", fv)