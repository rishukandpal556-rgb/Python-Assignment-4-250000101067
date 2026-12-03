"""Q09: Calculate sine, cosine, and tangent for an angle in degrees."""
import math
angle_degrees = float(input("Enter an angle in degrees: "))
angle_radians = math.radians(angle_degrees)
print("Sine:", math.sin(angle_radians))
print("Cosine:", math.cos(angle_radians))
if math.isclose(math.cos(angle_radians), 0.0, abs_tol=1e-12):
    print("Tangent is undefined for this angle.")
else:
    print("Tangent:", math.tan(angle_radians))
