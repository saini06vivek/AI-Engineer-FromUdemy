order_amount= int(input("Enter the order amount: "))

order_fees =0 if order_amount>=300 else 30

print(f"Order fees is {order_fees}")