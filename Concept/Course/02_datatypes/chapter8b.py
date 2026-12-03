# Python script to demonstrate the use of Operator overloading with lists and bytearray
base_liquid = ["water", "milk"]
extra_flavor = ["ginger"]

full_liquid_mix = base_liquid + extra_flavor
print(f"Full liquid mix: {full_liquid_mix}")

strong_brew = ["black tea", "water"] * 3
print(f"Strong brew: {strong_brew}")

# bytearray is a mutable sequence of bytes, often used for binary data manipulation
# bytearray example
raw_spice_data = bytearray(b"CINNAMON")
raw_spice_data = raw_spice_data.replace(b"CINNA", b"CARD")  # Replacing part of the bytearray
print(f"Bytes: {raw_spice_data}")
