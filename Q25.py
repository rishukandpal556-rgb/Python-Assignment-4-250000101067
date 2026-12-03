"""Q25: Find a string's length without using len()."""
def string_length(text):
    count = 0
    for _ in text:
        count += 1
    return count

text = input("Enter a string: ")
print("Length:", string_length(text))
