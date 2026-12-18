# Remove all keys from a dictionary whose values are None or empty strings.
# Input:
# 4
# name Ali
# age NONE
# city
# role dev
#
# Output:
# {'name': 'Ali', 'age': None, 'city': '', 'role': 'dev'}
# {'name': 'Ali', 'role': 'dev'}

n = int(input())

dict = {}

for i in range(n):
    line = input()
    parts = line.split(maxsplit=1)

    key = parts[0]

    if len(parts) == 1:
        value = ''
    elif parts[1] == 'NONE':
        value = None
    else:
        value = parts[1]

    dict[key] = value

print(dict)

remove = []

for key, value in dict.items():
    if value is None or value == '':
        remove.append(key)

for key in remove:
    dict.pop(key)

print(dict)
