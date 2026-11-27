def analyse_marks(marks):
    passed = 0
    failed = 0
    
    highest = max(marks)
    lowest = min(marks)
    average = sum(marks)/len(marks)
    
    for mark in marks:
        if mark >= 50:
            passed = passed + 1
        else:
            failed = failed + 1
    
    return highest, lowest, average, passed, failed

student_marks = [78, 45, 82, 39, 67, 50, 91]

highest, lowest, average, passed, failed = analyse_marks(student_marks)

print("Highest mark:", highest)
print("Lowest mark:", lowest)
print(f"Average mark: {average:.2f}")
print("Number of students who passed:", passed)
print("Number of students who failed:", failed)