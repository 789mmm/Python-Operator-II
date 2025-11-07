height = float(input("Enter your height in meters: "))
weight = float(input("Enter your weight in kilograms: "))
Bmi = weight / (height /100)**2
print("Your BMI is:", Bmi)
if Bmi <= 18.4:
    print("You are underweight.")
elif Bmi <= 24.9:
    print("You are helthy.")
elif Bmi <= 29.9:
    print("You are overweight.")
elif Bmi <= 34.9:
    print("You are severely overweight.")
elif Bmi <= 39.9:
    print("You are obese.")
else:
    print("You are severely obese.")