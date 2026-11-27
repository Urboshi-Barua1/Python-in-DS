items = ["Notebook", "Pen", "Calculator", "Folder"]
prices = [120.0, 15.0, 850.0, 80.0]
quantities = [2, 5, 1, 3]

subtotal = 0

for index in range(len(items)):
    line_total = prices[index] * quantities[index]
    subtotal = subtotal + line_total
    
    print(items[index], f": Tk {line_total:.2f}")
    
if subtotal >= 1000:
    discount = subtotal * 0.10
    after_discount = subtotal - discount
elif subtotal >= 500 and subtotal < 1000:
    discount = subtotal * 0.05
    after_discount = subtotal - discount
else:
    discount = 0
    after_discount = subtotal - discount
    
if after_discount >= 1000:
    delivery = 0
    final = after_discount + delivery
else:
    delivery = 60
    final = after_discount + delivery
    
print(f"Subtotal: Tk {subtotal:.2f}")
print(f"Discount: Tk {discount:.2f}")
print(f"Delivery charge: Tk {delivery:.2f}")
print(f"Final total: Tk {final:.2f}")
