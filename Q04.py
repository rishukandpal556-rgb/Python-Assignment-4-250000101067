"""Q04: Demonstrate int(), float(), and str() conversions."""
integer_value = int(input("Enter an integer: "))
float_value = float(input("Enter a decimal number: "))
text_value = str(integer_value)
print("Integer:", integer_value, type(integer_value))
print("Float:", float_value, type(float_value))
print("Integer converted to string:", text_value, type(text_value))
