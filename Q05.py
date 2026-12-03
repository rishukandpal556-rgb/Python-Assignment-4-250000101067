"""Q05: Display a positive integer in binary, octal, and hexadecimal."""
number = int(input("Enter a non-negative integer: "))
if number >= 0:
    print("Binary:", bin(number))
    print("Octal:", oct(number))
    print("Hexadecimal:", hex(number))
else:
    print("Please enter a non-negative integer.")
