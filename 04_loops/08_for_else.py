staff = [("amit",16), ("zara",17),("raj",15)]

for name , age in staff:
    if age>=18:
        print(f"{name}: is eligible ")
        break
else:
    print("No one is eligible")