import json

with open("menu.json","r",encoding="utf-8") as file:
    menu=json.load(file)

for item in menu:
    print(f"{item['name']}-{item['category']}-{item['price']} som")
    i=min(item)

print("\n---pizza menu----\n")
for item in menu:
    if item["category"]=="Pizza":
        print(f"{item["name"]}-{item["price"]}")

max_item=max(menu,key=lambda x: x["price"])
min_item=min(menu,key=lambda x: x["price"])
print("\nEng qimmat taom:")
print(f"{max_item['name']} - {max_item['price']} so'm")

print("\nEng arzon taom:")
print(f"{min_item['name']} - {min_item['price']} so'm")