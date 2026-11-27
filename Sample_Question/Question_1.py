mark = int(input("\nEnter student's mark: "))

if mark >= 0 and mark <= 100:
    if mark >= 80 and mark <= 100:
        grade = 'A'
    elif mark >= 70 and mark < 80:
        grade = 'B'
    elif mark >= 60 and mark < 700:
        grade = 'C'
    elif mark >= 50 and mark < 60:
        grade = 'D'
    else:
        grade = 'F'
    
    if mark >= 50:
        status = 'Pass'
    else:
        status = 'Fail'
    
    print("\nGrade:", grade)
    print("Result:", status)

else:
    print("Invalid mark!")