 # Find the most frequent character in a string using a frequency dictionary.
 # Input:
 # mississippi
 # Output:
 # i


line = input()
counts = dict()

for char in line:
   counts[char] = counts.get(char, 0) + 1

bigcount = None
bigword = None

for char, count in counts.items():
    if bigcount is None or count > bigcount:
        bigword = char
        bigcount = count

print(bigword)
