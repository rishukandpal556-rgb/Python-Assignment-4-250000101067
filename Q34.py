"""Q34: Return uppercase and lowercase character counts."""
def count_cases(text):
    uppercase = sum(1 for char in text if char.isupper())
    lowercase = sum(1 for char in text if char.islower())
    return uppercase, lowercase

text = input("Enter a string: ")
uppercase, lowercase = count_cases(text)
print("Uppercase:", uppercase)
print("Lowercase:", lowercase)
