import json
with open("weather.json","r",encoding="utf-8") as f:
    data=json.load(f)
for weather in data:
    print(f"{weather['city']}-{weather['date']}---{weather['temperature']}-{weather['humidity']}")
max_f=max(data,key=lambda x: x["temperature"])
min_f=min(data,key=lambda x: x["temperature"])
print(f"\neng issiq shahar: {max_f['city']}")
print(f"\neng sovuq shahar: {min_f['city']}")


#ortacha topish
total=0
for weather in data:
    total+=weather['temperature']
ortacha=total/len(data)
print(f"\nortacha temperature: {ortacha}")