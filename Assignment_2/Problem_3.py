stock = {"pen": 12, "book": 3, "bag": 2, "ruler": 9, "calculator": 1}

products = {}

total = 0

for key in stock:
    total = total + stock[key]
    
    if stock[key] < 5:
        products[key] = stock[key]

print("Total number of units in stock:", total)
print("Low stock:", products)