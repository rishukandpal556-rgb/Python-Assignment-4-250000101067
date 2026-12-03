"""Q19: Check whether a string is a palindrome using a function."""
def is_palindrome(text):
    normalized = "".join(char.casefold() for char in text if char.isalnum())
    return normalized == normalized[::-1]

text = input("Enter a string: ")
print("Palindrome" if is_palindrome(text) else "Not a palindrome")
