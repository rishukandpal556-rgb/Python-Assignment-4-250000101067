"""Q30: Demonstrate keyword arguments."""
def describe_student(name, roll_number, branch):
    print(f"Name: {name}; Roll number: {roll_number}; Branch: {branch}")

describe_student(branch="CSE", name="Asha", roll_number=101)
