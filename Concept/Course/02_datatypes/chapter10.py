chai_order = dict(type="Masala Chai", size="Medium", sugar_level=3, milk_type="Whole Milk")
# print(f"Chai Order: {chai_order}")

chai_recipe = {}
chai_recipe["base"] = "black tea"
chai_recipe["liquid"] = "milk"

# print(f"Recipe Base: {chai_recipe['base']}")
del chai_recipe["liquid"]
# print(f"Chai Recipe after deleting liquid: {chai_recipe}")

# print(f"Is 'sugar_level' in chai_order? {'sugar_level' in chai_order}")

chai_order = {"type": "Masala Chai", "size": "Medium", "sugar_level": 3, "milk_type": "Whole Milk"}
# print(f"Order details: {chai_order.keys()}")
# print(f"Order values: {chai_order.values()}")
# print(f"Order items: {chai_order.items()}")
last_item = chai_order.popitem()
# print(f"Last item removed from order: {last_item}")

extra_spices = {"cinnamon": "crushed", "ginger": "sliced"}
chai_recipe.update(extra_spices)
# print(f"Updated Chai Recipe: {chai_recipe}")

# chai_size = chai_order["size"]
# print(f"Chai Size: {chai_size}")

# customer_note = chai_order["customer_note"]
# print(f"Customer Note: {customer_note}")  # This will raise a KeyError since 'customer_note' does not exist in chai_order

customer_note = chai_order.get("customer_note", "No special instructions")
print(f"Customer Note: {customer_note}")  # This will print "No special instructions" since 'customer_note' does not exist in chai_order
