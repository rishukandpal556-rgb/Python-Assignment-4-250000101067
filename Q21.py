"""Q21: Calculate the sum of a number's digits using a function."""
def digit_sum(number):
    return sum(int(digit) for digit in str(abs(number)))

number = int(input("Enter an integer: "))
print("Sum of digits:", digit_sum(number))
