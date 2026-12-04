snacks = input("What snacks do you want to have? ").lower()

if snacks in ["cookies", "samosa"]:
    print(f"Thanks for ordering {snacks}!! Your order have been confirmed.")
else:
    print(f"Sorry, {snacks} is not available currently, please order something else!!")