"""Q16: Find the greatest of three numbers with a function."""
def greatest_of_three(first, second, third):
    return max(first, second, third)

numbers = [float(input(f"Enter number {index}: ")) for index in range(1, 4)]
print("Greatest:", greatest_of_three(*numbers))
