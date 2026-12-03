"""Q27: Return the greatest of three arguments."""
def greatest(first, second, third):
    return max(first, second, third)

first = float(input("Enter the first number: "))
second = float(input("Enter the second number: "))
third = float(input("Enter the third number: "))
print("Greatest:", greatest(first, second, third))
