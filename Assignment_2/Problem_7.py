students = [
    {"name": "Amina", "major": "AMDS"},
    {"name": "Maya", "major": "Economics"},
    {"name": "Disha", "major": "AMDS"},
    {"name": "Nora", "major": "Public Health"},
    {"name": "Lina", "major": "Economics"}
]

majors = {}
numbers = {}

#to group up students of same major
for student in students:
    major = student["major"]
    name = student["name"]
    
    if major not in majors:
        majors[major] = []
    
    majors[major].append(name)

#to count number of students per major
for major in majors:
    numbers[major] = len(majors[major])

print("Groups:", majors)
print("Counts:", numbers)