delivery_1 = {"pen": 12, "book": 5, "bag": 2}
delivery_2 = {"book": 4, "ruler": 10, "pen": 3}

combined = {}
total = 0

#to add key and value to 3rd dict
for item in delivery_1:
    combined[item] = delivery_1[item]

#to add key and value to 3rd dict and combine existing key values
for item in delivery_2:
    combined[item] = combined.get(item, 0) + delivery_2[item]

for item in combined:
    total = total + combined[item]

print("Combined delivery:", combined)
print("Grand total:", total)