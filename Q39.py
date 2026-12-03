"""Q39: Modify a global variable using the global keyword."""
count = 0

def increment_count():
    global count
    count += 1

print("Before function:", count)
increment_count()
print("After function:", count)
