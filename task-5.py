# Check whether two strings are anagrams using character count dictionaries.
# Input:
# listen silent
# Output:
# Anagram


line = input()
str1, str2 = line.split()

count1 = dict()
count2 = dict()

for char in str1:
    count1[char] = count1.get(char, 0) + 1

for char in str2:
    count2[char] = count2.get(char, 0) + 1

if count1 == count2:
    print('Anagrams')
else:
    print('Not anagrams')