indian_chai_flavors = {
    "Masala Chai": "out of stock",
    "Ginger (Adrak) Chai": 45,
    "Cardamom (Elaichi) Chai": 12,
    "Kadak (Karak) Chai": "out of stock",
    "Cutting Chai": 10,
    "Sulaimani Chai": "discontinued",
    "Kashmiri Kahwa": 10,
    "Noon Chai (Pink Tea)": "out of stock",
    "Irani Chai": "discontinued",
    "Saffron & Rose Chai": "out of stock",
    "Tandoori Chai": "out of stock",
    "Lemon & Honey Chai": 14,
}

for flavor, status in indian_chai_flavors.items():
    if status == "out of stock":
        print(f"{flavor} is out of stock. Skipping current iteration...")
        continue
    elif status == "discontinued":
        print(f"{flavor} is dicontinued. Exiting out of loop...")
        break
    else:
        print(f"{flavor} is ready...")
