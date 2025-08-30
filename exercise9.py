# recursive function to calculate sum
def recursive_sum(n):
    # Base case: if n is 1 or less, return n
    if n <= 1:
        return n
    else:
        # Recursive case: n + sum of numbers up to n-1
        return n + recursive_sum(n - 1)


#function to print the result
def print_sum(n):
    result = recursive_sum(n)
    print(f"Sum from 1 to {n} is {result}")


print_sum(4)
