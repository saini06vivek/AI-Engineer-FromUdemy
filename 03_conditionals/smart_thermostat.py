device_status = input("Tell device is active or not: ").lower()

if device_status == "active":
    device_temp = int(input("Tell device temp : "))
    if device_temp >=35:
        print("warn : High Temperature..")
    else:
        print("Normal temperature..")
else:
    print("Device is offline..")
    
