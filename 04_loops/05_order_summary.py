names = ["vivek","mohit","atul","ajay"]
bills =[100,200,300,400]

for name,amount in zip(names,bills):
    print(f"{name}: paid {amount}: rupees")