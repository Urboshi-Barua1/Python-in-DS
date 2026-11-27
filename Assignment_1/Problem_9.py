scores = [
[78, 82, 91],
[65, 70, 68],
[90, 88, 94],
[55, 61, 58]
]

averages = []
passed = 0

#to get each student total score and average
for student in range(len(scores)):
    total = 0
    for score in scores[student]:
        total = total + score
    average = total/len(scores[student])
    averages.append(average)
    
    print(f"Student {student} : Total = {total}, Average = {average:.2f}")

#to get number of passed students
for score in averages:
    if score >= 60:
        passed = passed + 1

#to get the high scorers position
highest = 0
for index in range(len(averages)):
    if averages[index] > averages[highest]:
        highest = index

print("Averages:", [round(score, 2) for score in averages])
print("Number of passing students:", passed)
print("Index of the student with the highest average:", highest)