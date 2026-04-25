import json

with open("ticket.json","r",encoding="utf-8") as file:
    flights=json.load(file)

for flight in flights:
    if flight["from"]=="Tashkent":
        print(f"{flight["flight"]}-{flight["from"]}-{flight["to"]}")
total_seats=sum(flight["seats"] for flight in flights)
max_f=max(flights,key=lambda x: x["price"])
min_f=min(flights,key=lambda x: x["price"])
print("\nEng qimmat reys:")
print(f"{max_f['flight']}-{max_f['from']} - {max_f['to']}-{max_f['price']} som")
print("\nEng arzon reys:")
print(f"{min_f['flight']}{min_f['from']} - {min_f['to']}-{min_f['price']} som")
print(f"\nUmumiy o‘rinlar soni:{total_seats} ta")