import json

text = '{"name": "ABC","Module": "QHO444","Uni": "SOL"}'
con = json.loads(text)

print("==== Text ====")
print(text)
print("==== Text ====")

print("==== JSON converted ====")
print(con)
print("==== JSON converted ====")

print(type(text))
print(type(con))
