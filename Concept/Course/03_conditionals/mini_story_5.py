order_amount = int(input("Enter order amount: "))

# final_amount = order_amount + 30 if order_amount <= 300 else order_amount
final_amount = order_amount if order_amount > 300 else order_amount + 30

print(f"You order amount is ₹{order_amount} and final amount is ₹{final_amount}")
