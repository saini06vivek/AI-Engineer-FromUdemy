seat_type =  input("Enter seat type (sleeper/general/ac/luxury : ").lower()

match seat_type:
    case "sleeper":
        print("No ac .. Seats avilable")
    case "general":
        print("General coach")
    case "ac":
        print("ac")
    case "luxury":
        print("luxury")
    case _:
        print("Invalid Seat Type")