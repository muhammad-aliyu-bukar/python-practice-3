def grade_checker(score):
    if score >= 90:
        print("Your grade is A")
    elif score >= 80:
        print("Your grade is B")
    elif score >= 70:
        print("Your grade is C")
    elif score >= 60:
        print("Your grade is D")
    else:
        print("Your grade is F")


grade_checker(77)

"""def grade_checker(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"


grade = grade_checker(77)
print("Your grade is", grade)"""
