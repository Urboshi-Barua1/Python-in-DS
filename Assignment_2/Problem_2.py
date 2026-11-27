prices = {"pen": 15, "book": 120, "bag": 850}
requested_items = ["book", "ruler", "pen"]

for item in requested_items:
    price = prices.get(item, "not found")
    
    if price == "not found":
        print(item, ":", price)
    else:
        print(item, ": Tk", price)