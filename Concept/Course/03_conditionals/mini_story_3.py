cup_size = input("Enter one of cup sizes (small/medium/large): ").lower()

if cup_size == "small":
    print("Cost is ₹10")
elif cup_size == "medium":
    print("Cost is ₹15")
elif cup_size == "large":
    print("Cost is ₹20")
else:
    print("Invalid cup size...")
