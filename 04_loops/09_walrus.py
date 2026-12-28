# value = 13
# remainder = value % 5

# if remainder:
    # print(f"not devisible, remainder is {remainder}")

value =13 

if (remainder := value % 5):
    print(f"not devisible, remainder is {remainder}")


avilable_sizes = ["small","medium","large"]

if(requested_size :=input("Enter size: ").lower()) in avilable_sizes:
    print(f"serving {requested_size} chai")
else:
    print(f"{requested_size} not avilable")


flavors = ["masala","lemon","ginger","tulsi"]

print("avilable flavors: ", flavors)

while (flavor := input("Enter flavour : ").lower()) not in flavors:
    print(f"{flavor} not in flavors")
print(f"you choose {flavor}")