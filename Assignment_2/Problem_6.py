marks = [88, 74, 93, -5, 61, 47, 105, 82, 59]

valid = []
grades = {'A': 0, 'B': 0, 'C': 0, 'F': 0}

for mark in marks:
    if mark >= 0 and mark <=100:
        valid.append(mark)

for mark in valid:
    if mark >= 80:
        grades['A'] = grades['A'] + 1
    elif mark >= 70 and mark < 80:
        grades['B'] = grades['B'] + 1
    elif mark >= 60 and mark < 70:
        grades['C'] = grades['C'] + 1
    else:
        grades['F'] = grades['F'] + 1

average = sum(valid)/len(valid)

print("Valid marks:", valid)
print("Grade counts:", grades)
print(f"Average: {average:.2f}")