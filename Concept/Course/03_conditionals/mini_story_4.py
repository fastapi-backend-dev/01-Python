device_status = "idle"
temperature = 28

if device_status == "active":
    if temperature > 35:
        print("High temperature alert!!")
    else:
        print("Temperatur is normal!!")
else:
    print("Device is offline")
