numbers = [4, 7, 2, 7, 9, 7, 1]
target = 7

position = []
occurrences = 0
first_occurrence = -1

#to get total occurrences and make the position list
for index in range(len(numbers)):
    if numbers[index] == target:
        position.append(index)
        occurrences = occurrences + 1

#to get the first occurrence only
for index in range(len(numbers)):
    if numbers[index] == target:
        first_occurrence = index
        break
    
print("Target:", target)
print("Positions:", position)
print("Number of occurrences:", occurrences)

if first_occurrence == -1:
    print("First occurrence: Not found.")
else:
    print("First occurrence:", first_occurrence)