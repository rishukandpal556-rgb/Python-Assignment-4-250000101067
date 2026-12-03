"""Q02: Find maximum and minimum values in a collection."""
values = [float(value) for value in input("Enter numbers separated by spaces: ").split()]
if values:
    print("Maximum:", max(values))
    print("Minimum:", min(values))
else:
    print("No numbers were entered.")
