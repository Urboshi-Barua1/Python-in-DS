marks = [88, 74, 93, -5, 61, 47, 105, 82, 59]

valid_marks = []
count_a = 0
count_b = 0
count_c = 0
count_f = 0

for mark in marks:
    if mark >= 0 and mark <= 100:
        valid_marks.append(mark)
        
        if mark >= 80:
            count_a = count_a + 1
        elif mark >= 70 and mark < 80:
            count_b = count_b + 1
        elif mark >= 60 and mark <70 :
            count_c = count_c + 1
        else:
            count_f = count_f + 1
    else:
        continue

average = sum(valid_marks)/len(valid_marks)

print("Valid marks:", valid_marks)
print("Grade counts: A =", count_a, ", B =", count_b, ", C =", count_c, ", F =", count_f)
print(f"Average: {average:.2f}")
print("Highest:", max(valid_marks))
print("Lowest:", min(valid_marks))