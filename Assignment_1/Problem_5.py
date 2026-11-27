items = ["pen", "book", "pen", "bag", "book", "ruler", "pen"]

unique = []
duplicates = []

for item in items:
    if item not in unique:
        unique.append(item)
    else:
        duplicates.append(item)

print("Unique items:", unique)
print("Repeated occurrences:", duplicates)