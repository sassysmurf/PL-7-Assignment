# Merge two dictionaries into one, keeping the second dictionary's
# values on duplicate keys.
# Input:
# {'a': 1, 'b': 2} {'b': 3, 'c': 4}
# Output:
# {'a': 1, 'b': 3, 'c': 4}

import ast

line = input()
# find where the first dictionary ends
end = line.index('}') + 1

# separate the two dictioneries
dict1 = ast.literal_eval(line[:end])
dict2 = ast.literal_eval(line[end:])

merged = {}

for key, value in dict1.items():
    merged[key] = value

for key, value in dict2.items():
    merged[key] = value

print(merged)
