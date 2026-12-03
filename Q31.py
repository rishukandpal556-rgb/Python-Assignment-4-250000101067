"""Q31: Demonstrate a default argument."""
def greet(name, greeting="Hello"):
    print(f"{greeting}, {name}!")

greet("Asha")
greet("Ravi", greeting="Welcome")
