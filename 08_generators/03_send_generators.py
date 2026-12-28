def chai_customer():
    print("Welcome")
    order = yield
    while True:
        print(f"preparing : {order}")
        order = yield

stall = chai_customer()
next(stall) # start generator

stall.send("masala chai")
stall.send("ginger chai")
