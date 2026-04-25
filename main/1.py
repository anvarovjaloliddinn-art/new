import json

with open("orders.json","r",encoding="utf-8") as f:
    data=json.load(f)

max_total = 0
top_customer = ""

for order in data:
    total = 0
    
    for item in order["items"]:
        total += item["price"] * item["quantity"]
    
    print(f"{order['customer_name']} - Jami: ${total}")
    
    if total > max_total:
        max_total = total
        top_customer = order["customer_name"]

print("\nEng katta buyurtma:")
print(f"{top_customer} - ${max_total}")