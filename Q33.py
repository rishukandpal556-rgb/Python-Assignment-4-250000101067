"""Q33: Accept a list and return its largest element."""
def largest(values):
    if not values:
        raise ValueError("The list must not be empty.")
    return max(values)

values = [float(value) for value in input("Enter numbers separated by spaces: ").split()]
if values:
    print("Largest:", largest(values))
else:
    print("No numbers were entered.")
