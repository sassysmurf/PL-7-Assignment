# Swap keys and values in a dictionary (invert a dictionary).
# Input:
# {'a': 1, 'b': 2, 'c': 3}
# Output:
# {1: 'a', 2: 'b', 3: 'c'}
import ast

line = input()

original = ast.literal_eval(line)

inverted = {}

for key, value in original.items():
    inverted[value] = key

print(inverted)
