"""Q15: Check even or odd using a function."""
def even_or_odd(number):
    return "even" if number % 2 == 0 else "odd"

number = int(input("Enter an integer: "))
print(f"{number} is {even_or_odd(number)}.")
