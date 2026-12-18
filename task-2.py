# Count how many times each word appears in a sentence using a dictionary.
# Input:
# to be or not to be
# Output:
# {'to': 2, 'be': 2, 'or': 1, 'not': 1}

counts = dict()
print('Enter a line of text:')
line = input('')

words = line.split()

for word in words:
    counts[word] = counts.get(word, 0) + 1

print(counts)