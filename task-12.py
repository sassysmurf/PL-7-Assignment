# Map number words to digits using a dictionary and compute their sum.
# Input:
# one plus four plus two
# Output:
# 7

numbers = {
    'one': 1,
    'two': 2,
    'three': 3,
    'four': 4,
    'five': 5,
    'six': 6,
    'seven': 7,
    'eight': 8,
    'nine': 9,
    'zero': 0
}

line = input()
words = line.split()

total = 0

for word in words:
    if word in numbers:
        total += numbers[word]

print(total)
