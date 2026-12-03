"""Q38: Show local and global variables with the same name."""
value = "global value"

def show_values():
    value = "local value"
    print("Inside function:", value)

show_values()
print("Outside function:", value)
