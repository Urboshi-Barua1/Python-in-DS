products = {
    "rice": 75,
    "milk": 90,
    "bread": 55,
    "egg": 15,
    "apple": 180,
    "oil": 190,
    "sugar": 130,
    "salt": 45,
    "soap": 60,
    "tea": 220
}

print("\nAvailable products and their unit price:")
for item, price in products.items():
    print(item, ": Tk", price)

order = {}

while True:
    item = input("\nEnter product name (type done when finished): ").lower()
    
    if item == "done":
        break
    
    if item not in products:
        print("Product not available")
    else:
        quantity = int(input("Enter quantity: "))
    
    if quantity <= 0:
        print("Invalid quantity")
        continue
    
    if item in order:
        order[item] = order[item] + quantity
    else:
        order[item] = quantity

print("\n========== GROCERY BILL ==========")
print("Product\tPrice\tQuantity\tItem Total")

grand_total = 0

for item, quantity in order.items():
    price = products[item]
    item_total = price * quantity

    print(item, "\t", price, "\t", quantity, "\t\t", item_total)
    
    grand_total += item_total

print("----------------------------------")
print("Grand Total:", grand_total)