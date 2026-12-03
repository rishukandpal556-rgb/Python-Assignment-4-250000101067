"""Q40: Show same-named local variables in separate functions."""
def first_function():
    message = "Local to the first function"
    print(message)

def second_function():
    message = "Local to the second function"
    print(message)

first_function()
second_function()
