sales = [
    {"product": "Pen", "quantity": 3, "price": 15},
    {"product": "Book", "quantity": 2, "price": 120},
    {"product": "Pen", "quantity": 5, "price": 15},
    {"product": "Bag", "quantity": 1, "price": 850},
    {"product": "Book", "quantity": -1, "price": 120},
    {"product": "Ruler", "quantity": 4, "price": 20}
]

product_revenue = {}
total_revenue = 0
high_revenue_transaction = []
invalids = 0

for sale in sales:
    product = sale["product"]
    quantity = sale["quantity"]
    price = sale["price"]
    
    #to ignore records
    if quantity <= 0 or price < 0:
        invalids = invalids + 1
        continue
    
    #to get revenue of each transaction
    revenue = quantity * price
    
    #to make dict of each product revenue
    if product in product_revenue:
        product_revenue[product] = product_revenue[product] + revenue
    else:
        product_revenue[product] = revenue
    
    #to get total revenue
    total_revenue = total_revenue + revenue
    
    #to get revenues more than 200
    if revenue >= 200:
        high_revenue_transaction.append(sale)

highest_revenue = max(product_revenue, key=product_revenue.get)

print("The revenue of each product:", product_revenue)
print("Total revenue: Tk", total_revenue)
print(f"The product with the highest total revenue: {highest_revenue} ({product_revenue[highest_revenue]})")
print("Transactions whose revenue is at least Tk 200:", high_revenue_transaction)
print("Number of invalid records:", invalids)