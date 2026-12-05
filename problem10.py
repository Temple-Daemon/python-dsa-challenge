def count_vowels(text):
    total = 0
    for letter in text.lower():
        if letter in "aeiou":
            total = total + 1
    return total
print(count_vowels("Temple"))
print(count_vowels("PYTHON"))
print(count_vowels("Engineering"))
print(count_vowels("rhythm"))
print(count_vowels("Education"))
print(count_vowels(""))
print(count_vowels("AEIOU"))
print(count_vowels("12345"))
print(count_vowels("Hello World!"))
print(count_vowels("Beautiful"))        