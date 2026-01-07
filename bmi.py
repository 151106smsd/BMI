# -------- AGE SELECTION --------
choice_age = 2
if choice_age == 1: age = 25
elif choice_age == 2: age = 35
elif choice_age == 3: age = 45
elif choice_age == 4: age = 55
elif choice_age == 5: age = 65
else: age = 35

# -------- WEIGHT SELECTION --------
choice_weight = 3
if choice_weight == 1: weight = 35
elif choice_weight == 2: weight = 45
elif choice_weight == 3: weight = 55
elif choice_weight == 4: weight = 65
elif choice_weight == 5: weight = 75
else: weight = 55

# -------- HEIGHT SELECTION --------
choice_height = 3
if choice_height == 1: height = 1.50
elif choice_height == 2: height = 1.60
elif choice_height == 3: height = 1.70
elif choice_height == 4: height = 1.80
else: height = 1.60

# -------- BMI CALCULATION --------
bmi = round(weight / (height * height), 2)

if bmi < 18.5: category = "Underweight"
elif bmi < 24.9: category = "Normal"
elif bmi < 29.9: category = "Overweight"
else: category = "Obese"

print("Age:", age)
print("Weight:", weight, "kg")
print("Height:", height, "m")
print("BMI:", bmi)
print("Category:", category)
