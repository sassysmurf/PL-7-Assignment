# Task: Student Records Dictionary (studentID : [values])
# Read n student records, where each student has an ID, a name, a major, and a GPA. Store them in a dictionary mapping each studentID to a list [name, major, gpa]. Then print all stored records.
# Input
# First line: integer n (1 <= n <= 100), number of students.
# Next n lines: student_id name major gpa separated by spaces.
# Output
# Print each entry as <student_id>: [<name>, <major>, <gpa>].
# Sample input:
# 3
# S101 Aigerim CS 3.85
# S102 Timur Math 3.40
# S103 Dana Physics 3.92
# Sample output:
# S101: ['Aigerim', 'CS', 3.85]
# S102: ['Timur', 'Math', 3.4]
# S103: ['Dana', 'Physics', 3.92]

n = int(input())

students = {}

for i in range(n):
    line = input().split()
    student_id, name, major, gpa = line
    gpa = float(gpa)

    students[student_id] = [name, major, gpa]

for student_id, details in students.items():
    print(f"{student_id}: {details}")
