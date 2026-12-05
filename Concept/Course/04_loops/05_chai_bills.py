names = ['A', 'B', 'C', 'D', 'E']
bills = [21, 12, 18, 25, 34]

for name, bill in zip(names, bills):
    print(f"{name} paid Rs. {bill}")
