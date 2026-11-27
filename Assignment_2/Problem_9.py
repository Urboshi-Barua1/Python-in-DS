stock = {"pen": 10, "book": 5, "bag": 2}
transactions = [
    {"type": "receive", "item": "pen", "quantity": 4},
    {"type": "sell", "item": "book", "quantity": 3},
    {"type": "sell", "item": "bag", "quantity": 5},
    {"type": "receive", "item": "ruler", "quantity": 6},
    {"type": "sell", "item": "pen", "quantity": 8}
]

accepted = 0
rejected = 0

for transaction in transactions:
    type = transaction["type"]
    item = transaction["item"]
    quantity = transaction["quantity"]
    
    if type == "receive":
        if item in stock:
            stock[item] = stock[item] + quantity
        else:
            stock[item] = quantity
        accepted = accepted + 1
    
    elif type == "sell":
        if item in stock:
            if stock[item] >= quantity:
                stock[item] = stock[item] - quantity
                accepted = accepted + 1
            else:
                print("Rejected:", item, "not sufficient.")
                rejected = rejected + 1
        else:
            print("Rejected:", item, "not available.")
            rejected = rejected + 1

print("Final stock:", stock)
print("Numbers of accepted transactions:", accepted)
print("Numbers of rejected transactions:", rejected)