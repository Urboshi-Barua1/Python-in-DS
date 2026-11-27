words = ["model", "data", "python", "data", "model", "analysis", "data"]

occurrences = {}
duplicates = []

for word in words:
    if word in occurrences:
        occurrences[word] = occurrences[word] + 1
    else:
        occurrences[word] = 1

for word in occurrences:
    if occurrences[word] > 1:
        duplicates.append(word)

print("Frequency:", occurrences)
print("Repeated words:", duplicates)