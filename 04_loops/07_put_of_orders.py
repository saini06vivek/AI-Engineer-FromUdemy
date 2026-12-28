flavours = ["lemon","tulsi","ginger","spiced","plain"]
for flavour in flavours:
    if flavour == "tulsi":
        continue
    if flavour == "spiced":
        break
    print(f"{flavour}: found")
print("out side of the loop")