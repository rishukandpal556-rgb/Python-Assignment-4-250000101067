"""Q24: Count vowels in a string using a function."""
def count_vowels(text):
    return sum(1 for char in text.casefold() if char in "aeiou")

text = input("Enter a string: ")
print("Vowel count:", count_vowels(text))
