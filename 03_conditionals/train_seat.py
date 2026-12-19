seat_type = input("Enter seat type (sleeper/Ac/general/luxury)").lower()

match seat_type:
    case "sleeper":
        print("Sleeper - No AC , beds available")
    case "ac":
       print("Ac-Air conditioned,comfy ride")
    case "general":
        print("General - cheapest option, no reservation")
    case "luxury":
        print("Luxury-Premium seats with meals")
    case _:
        print("Invailid seat type")


