# Count how many times each character appears in a string using a dictionary.
# Input:
# banana
# Output:
# {'b': 1, 'a': 3, 'n': 2}


word = input()
dict = {}

for key in word:
    count = dict.get(key, 0)
    dict[key] = count + 1

print(dict)
