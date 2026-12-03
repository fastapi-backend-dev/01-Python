# Set is an unordered collection of unique elements

# In mathematics, a set is a collection of distinct objects, considered as an object in its own right.
# For example, the numbers 1, 2, and 3 are distinct objects when considered separately, but when they are considered
# collectively as the set {1, 2, 3}, they form a single object.
essential_spices = {"cinnamon", "cardamom", "cloves"}
optional_spices = {"nutmeg", "saffron", "cloves"}

# union: The union of two sets is a set containing all the elements of both sets.
# In Python, the union of two sets can be obtained using the `union()` method or the `|` operator.
all_spices = essential_spices | optional_spices
print(f"All spices: {all_spices}")

# intersection: The intersection of two sets is a set containing only the elements that are common to both sets.
# In Python, the intersection of two sets can be obtained using the `intersection()` method or the `&` operator.
common_spices = essential_spices & optional_spices
print(f"Common spices: {common_spices}")

# difference: The difference of two sets is a set containing the elements that are in the first set but not in the second set.
# In Python, the difference of two sets can be obtained using the `difference()` method or the `-` operator.
difference_spices = essential_spices - optional_spices
print(f"Essential spices (without optional): {difference_spices}")

# symmetric difference: The symmetric difference of two sets is a set containing the elements that are in either of the sets, but not in both.
# In Python, the symmetric difference of two sets can be obtained using the `symmetric_difference()` method or the `^` operator.
symmetric_diff_spices = essential_spices ^ optional_spices
print(f"Symmetric difference: {symmetric_diff_spices}")

# Membership testing: You can check if an element is in a set using the `in` keyword.
print(f"Is 'cinnamon' in essential_spices? {'cinnamon' in essential_spices}")
print(f"Is 'nutmeg' in essential_spices? {'nutmeg' in essential_spices}")
