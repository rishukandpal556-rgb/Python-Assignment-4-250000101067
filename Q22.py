"""Q22: Find the largest value in a list using a function."""
def largest(values):
    if not values:
        raise ValueError("The list must contain at least one value.")
    return max(values)

values = [float(value) for value in input("Enter numbers separated by spaces: ").split()]
if values:
    print("Largest:", largest(values))
else:
    print("No numbers were entered.")
