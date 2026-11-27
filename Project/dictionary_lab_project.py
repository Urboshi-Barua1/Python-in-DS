prices = {
    "rice": 75,
    "oil": 185,
    "sugar": 120,
    "milk": 95,
    "egg": 12,
    "flour": 65,
    "salt": 40,
    "lentil": 130,
    "potato": 45,
    "onion": 80,
    "tea": 250,
    "coffee": 450,
    "biscuit": 50,
    "soap": 70,
    "shampoo": 180
}

#to print original dict
print("\nAvailable products and their unit price:")
for item, price in prices.items():
    print(item, ": Tk", price)

order ={}
bill = {}
subtotal = 0

entries = int(input("\nEnter the number of order entries you want to provide: "))

#to get available items with correct quantity
for i in range(entries):
    item = input(f"\nEnter product {i + 1} name: ").lower()
    
    #to add to order
    if item not in prices:
        print(f"{item} not available")
        continue
    else:
        quantity = int(input("Enter quantity: "))
    
    if quantity <= 0:
        print("Invalid quantity! Quantity needs to be positive")
        continue
    
    order[item] = order.get(item, 0) + quantity

print("\nFinal combined order:", order)

#to add to bill and get subtotal
for item, quantity in order.items():
    unit_price = prices[item]
    item_total = unit_price * quantity
    
    bill[item] = {
        "quantity" : quantity,
        "unit_price" : unit_price,
        "total_cost" : item_total
    }
    
    subtotal = subtotal + item_total
    

#to get discount
if subtotal >= 1000:
    discount = subtotal * 0.05
else:
    discount = 0

#to get vat
vat = (subtotal - discount) * 0.02

#to get final amount
final_amount = subtotal - discount + vat

#to display itemized bill
print("\n================ GROCERY SHOP BILL ================")
print(f"{'Item':<15}{'Quantity':<12}{'Unit Price':<15}{'Total':<12}")
print("----------------------------------------------------")
for item, details in bill.items():
    print(
        f"{item:<15}"
        f"{details['quantity']:<12}"
        f"{details['unit_price']:<15.2f}"
        f"{details['total_cost']:<12.2f}"
    )
print("----------------------------------------------------")
print(f"{'Subtotal:':<30} Tk {subtotal:.2f}")

if discount > 0:
    print(f"{'Discount (5%):':<30} Tk {discount:.2f}")
else:
    print(f"{'Discount (0%):':<30} Tk {discount:.2f}")

print(f"{'VAT (2%):':<30} Tk {vat:.2f}")
print("----------------------------------------------------")
print(f"{'Final amount:':<30} Tk {final_amount:.2f}")
print("====================================================")
