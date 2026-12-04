ticket_type = input("Enter ticket type (sleeper/AC/general/luxury): ").lower()

match ticket_type:
    case "sleeper":
        print("You have booked 'Sleeper' class")
    case "ac":
        print("You have booked for 'AC' class")
    case "general":
        print("You have booked for 'General' class")
    case "luxury":
        print("You have booked for 'luxury' class")
    case _:
        print(f"Invalid seat type")
