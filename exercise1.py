def check_number(num):
    #basic arithmatics if no. is more than 0 output is +
    if num > 0:
        print("Positive")
    #if no. is less than 0 then output is negative
    elif num < 0:
        print("Negative")
    #else the output is zero
    else:
        print("Zero")


# Call the function with a number
check_number(-5)
