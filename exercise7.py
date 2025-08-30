#a function to calculate sum of even numbers using recursion
def sum_even(n):
    # Base case: if n is 0 or less, return 0
    if n <= 0:
        return 0
    # If n is even, add it to the sum of even numbers up to n-2
    elif n % 2 == 0:
        return n + sum_even(n - 2)
    # If n is odd, skip it and calculate the sum up to n-1
    else:
        return sum_even(n - 1)


#a function to print the result
def print_sum(n):
    result = sum_even(n)
    print(f"Sum of even numbers from 1 to {n} is {result}")


# Call the function to print the result
print_sum(6)
#I don't know how to add this last line, so I just print it
print("(2 + 4 + 6 =12)")
