# Group words by their first letter using a dictionary.
# Input:
# apple ant bat ball cherry
# Output:
# {'a': ['apple', 'ant'], 'b': ['bat', 'ball'], 'c': ['cherry']}

line = input()
words = line.split()

groups = {}

for word in words:
    char = word[0]

    if char not in groups:
        groups[char] = []

    groups[char].append(word)

print(groups)
