"""Q17: Calculate factorial using a user-defined function."""
def factorial(number):
    if number < 0:
        raise ValueError("Factorial requires a non-negative integer.")
    result = 1
    for value in range(2, number + 1):
        result *= value
    return result

number = int(input("Enter a non-negative integer: "))
if number >= 0:
    print(f"{number}! = {factorial(number)}")
else:
    print("Please enter a non-negative integer.")
