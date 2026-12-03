"""Q08: Calculate GCD and LCM using math functions."""
import math
first = int(input("Enter the first integer: "))
second = int(input("Enter the second integer: "))
gcd_value = math.gcd(first, second)
lcm_value = math.lcm(first, second)
print("GCD:", gcd_value)
print("LCM:", lcm_value)
