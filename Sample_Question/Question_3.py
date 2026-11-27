numbers = [12, 7, -4, 12, 18, 5, -3, 8, 18]

non_neg = []
unique = []
even_sum = 0
neg_count = 0

for number in numbers:
    if number < 0:
        neg_count = neg_count + 1
        continue
    
    non_neg.append(number)
    if number not in unique:
        unique.append(number)
    
    if number % 2 == 0:
        even_sum = even_sum + number

selected = numbers[1:8:2]

print("Original list:", numbers)
print("Non-negative values:", non_neg)
print("Unique non-negative values:", unique)
print("Sum of all even non-negative numbers:", even_sum)
print("Number of negative numbers:", neg_count)
print("Elements at indices 1, 3, 5 and 7:", selected)
