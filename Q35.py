"""Q35: Return both the sum and product of two numbers."""
def sum_and_product(first, second):
    return first + second, first * second

first = float(input("Enter the first number: "))
second = float(input("Enter the second number: "))
total, product = sum_and_product(first, second)
print("Sum:", total)
print("Product:", product)
