# Count how many vowels and consonants are in a string using a dictionary.
# Input:
# hello world
# Output:
# {'vowels': 3, 'consonants': 7}

line = input()

vowels = "aeiou"
count = {
    'vowels': 0,
    'consonants': 0
}

for char in line:
    if char in vowels:
        count['vowels'] += 1
    elif char.isalpha():
        count['consonants'] += 1

print(count)
