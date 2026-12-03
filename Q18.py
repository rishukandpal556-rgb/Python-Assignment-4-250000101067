"""Q18: Check whether a number is prime using a function."""
from math import isqrt

def is_prime(number):
    if number < 2:
        return False
    for divisor in range(2, isqrt(number) + 1):
        if number % divisor == 0:
            return False
    return True

number = int(input("Enter an integer: "))
print("Prime" if is_prime(number) else "Not prime")
