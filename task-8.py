# Group words by their length using a dictionary.
# Input:
# cat dog elephant fox ant
# Output:
# {3: ['cat', 'dog', 'fox', 'ant'], 8: ['elephant']}


line = input()
words = line.split()

groups = {}

for word in words:
    length = len(word)

    groups[length] = groups.get(length, []) + [word]

print(groups)
