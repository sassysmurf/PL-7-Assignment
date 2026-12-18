# Find the first non-repeating character in a string using a frequency dictionary.
# Input:
# aabbcddee
# Output:
# c

line = input()
counts = {}

for char in line:
    counts[char] = counts.get(char, 0) + 1

mincount = None
minchar = None

for char, count in counts.items():
    if mincount is None or count < mincount:
        minchar = char
        mincount = count

print(minchar)