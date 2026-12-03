"""Q32: Demonstrate variable-length arguments with *args."""
def display_numbers(*numbers):
    print("Arguments:", numbers)
    print("Sum:", sum(numbers))

display_numbers(2, 4, 6)
display_numbers(5, 10)
