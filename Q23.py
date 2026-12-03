"""Q23: Calculate the average of a list using a function."""
def average(values):
    if not values:
        raise ValueError("The list must not be empty.")
    return sum(values) / len(values)

values = [float(value) for value in input("Enter numbers separated by spaces: ").split()]
if values:
    print("Average:", average(values))
else:
    print("No numbers were entered.")
