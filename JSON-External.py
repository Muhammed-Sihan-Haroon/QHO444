import json

with open("test.json") as file:
    data = json.load(file)


#data["date"] = "2026-12-03"

print(type(data))
print(data["date"])

print(len(data["date"]))



