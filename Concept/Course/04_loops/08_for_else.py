staff = [("Krishna", 18), ("Kalyan", 14), ("Gokul", 15), ("Ganesh", 20)]

for name, age in staff:
    if age <= 21:
        print(f"{name} is eligible to manage staff...")
        break
else:
    print("No one is eligible to manage the staff...")
