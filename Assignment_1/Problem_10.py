temperatures = [29.5, 31.0, None, 33.5, 34.0, 32.0, 35.5, 36.0, None, 30.5, 28.0, 37.0, 38.0, 34.5]

clean = []
above_mean = []
hot = 0
current_run = 0
longest_run = 0
missing = []

#to get clean list and None positions
for index in range(len(temperatures)):
    value = temperatures[index]
    if value is not None:
        clean.append(value)
    else:
        missing.append(index)

mean = sum(clean)/len(clean)
minimum = min(clean)
maximum = max(clean)

#to get above mean and hot days
for value in clean:
    if value > mean:
        above_mean.append(value)
    
    if value >= 35:
        hot = hot + 1

#to get consecutive hot days
for value in temperatures:   
    if value is not None and value >= 35:
        current_run = current_run + 1
        
        if current_run > longest_run:
            longest_run = current_run
    else:
        current_run = 0

print("Clean list:", clean)
print(f"Mean temperature: {mean:.2f}")
print("Minimum temperature:", minimum)
print("Maximum temperature:", maximum)
print("Temperatures strictly above the mean:", above_mean)
print("Hot days:", hot)
print("Longest consecutive run of hot days:", longest_run)
print("Indices of missing readings:", missing)