#BMI Calculator:
#Write a Python program to calculate the Body Mass Index (BMI). Use the formula:

#BMI = ௐ௘௜௚௛௧(௄௚)
#(ு௘௜௚௛௧).మ

#Take Weight (in kilograms) and Height (in meters) as inputs from the user.
weight= float(input(" enter your weight in kg:"))
height = float(input("enter your height in meters:"))
BMI=weight / (height)**2
print ("Your BMI index is :", BMI)