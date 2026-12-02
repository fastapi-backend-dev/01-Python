# Encoding and Decoding
special_character_string = "Hola! ¿Cómo estás? Muy bien, gracias. ¿Y tú? El tiempo está soleado hoy. ¡Qué alegría!"

encoded_string = special_character_string.encode("utf-8")
decoded_string = encoded_string.decode("utf-8")

print(f"Original string: {special_character_string}")
print(f"Encoded string: {encoded_string}")
print(f"Decoded string: {decoded_string}")
