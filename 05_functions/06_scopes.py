# def serve_chai ():
#     chai_type = "masala" #local 
#     print(f"inside function : {chai_type}")

# chai_type = "lemon" #global

# serve_chai()

# print(f"outside function : {chai_type}")



def chai_counter ():
    chai_order ="lemon"
    def print_order():
        chai_order="masala"
        print(f"Inner : {chai_order}")
    print_order()
    print(f"outer : {chai_order}")

chai_counter()
chai_order = "Tulsi"
print(f"Global : {chai_order}")