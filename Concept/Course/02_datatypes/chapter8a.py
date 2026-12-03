ingredients = ["Water", "Milk", "Black tea"]
ingredients.append("Sugar")
print(f"Ingredients: {ingredients}")
ingredients.remove("Water")
print(f"Ingredients: {ingredients}")

spice_options = ["Cinnamon", "Cardamom", "Cloves"]
chai_ingredients = ["Water", "Milk"]
chai_ingredients.extend(spice_options)
print(f"Chai Ingredients: {chai_ingredients}")

chai_ingredients.insert(2, "Black tea")
print(f"Chai Ingredients after inserting Black tea: {chai_ingredients}")

last_added = chai_ingredients.pop()
print(f"Last added ingredient removed: {last_added}")
print(f"Chai Ingredients after removing last added: {chai_ingredients}")

chai_ingredients.reverse()
print(f"Chai Ingredients after reversing: {chai_ingredients}")

chai_ingredients.sort()
print(f"Chai Ingredients after sorting: {chai_ingredients}")

sugar_levels = [1, 2, 3, 4, 5]
print(f"Max sugar level: {max(sugar_levels)}")
print(f"Min sugar level: {min(sugar_levels)}")
