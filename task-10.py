# Find the key with the maximum value in a dictionary.
# Input:
# 3
# math 85
# cs 96
# art 78
# Output:
# {'math': 85, 'cs': 96, 'art': 78}
# cs

n = int(input())

scores = {}

for i in range(n):
    line = input()
    key, value = line.split()
    scores[key] = int(value)

maxcount = None
maxword = None

for key, value in scores.items():
    if maxcount is None or value > maxcount:
        maxcount = value
        maxword = key

print(scores)
print(maxword)



print()
