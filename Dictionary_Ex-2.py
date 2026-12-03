weds = {"Cake": 1, "Car": 2, "Guests":80}
# Guest to be changer 80 to 120
print("Guest" in weds)
print(weds.get("Guests",10))

weds["Guest"] = 120

del weds["Guest"]

print(weds)
