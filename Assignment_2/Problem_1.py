student = {"name": "Amina", "age": 20, "score": 78}

student.update({"score": 85})
student["major"] = "AMDS"
removed = student.pop("age")

print("Updated student:", student)
print("Removed age:", removed)