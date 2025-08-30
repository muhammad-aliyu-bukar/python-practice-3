# func to calculate and categorize BMI
def bmi_checker():
    # user input weight and height
    weight = float(input("Enter your weight (kg): "))
    height = float(input("Enter your height (m): "))
    # Calculate BMI
    bmi = weight / (height * height)
    #BMI category's
    if bmi < 18.5:
        category = "Underweight"
    elif bmi < 25:
        category = "Normal weight"
    elif bmi < 30:
        category = "Overweight"
    else:
        category = "Obese"
    print(f"Your BMI is {bmi:.2f}")
    print(f"Category: {category}")
#Call the function
bmi_checker()