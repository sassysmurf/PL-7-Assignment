# Store student test scores in a dictionary, then print each student's name and whether they passed (60 or higher) or failed (below 60).
# Input:
# Aigerim 85
# Timur 52
# Nurlan 60
# Dana 47

# Output:
# {'Aigerim': 85, 'Timur': 52, 'Nurlan': 60, 'Dana': 47}
# Aigerim: Pass
# Timur: Fail
# Nurlan: Pass
# Dana: Fail

scores = {}

while True:
    line = input()

    if line == '':
        break

    key, value = line.split()
    scores[key] = int(value)

print(scores)

for key, value in scores.items():
    if value >= 60:
        print(key + ': Pass')
    else:
        print(key + ': Fail')
