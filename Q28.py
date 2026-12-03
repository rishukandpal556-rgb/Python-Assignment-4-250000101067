"""Q28: Calculate simple interest with arguments and a return value."""
def simple_interest(principal, rate, time):
    return principal * rate * time / 100

principal = float(input("Enter principal: "))
rate = float(input("Enter annual rate (%): "))
time = float(input("Enter time in years: "))
print("Simple interest:", simple_interest(principal, rate, time))
