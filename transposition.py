def transposition_encrypt(text, key):
    cipher_text = ""

    # Loop through each column
    for col in range(key):
        position = col
        # Pick characters by jumping key steps
        while position < len(text):
            cipher_text += text[position]
            position += key
    return cipher_text
# Example
plain_text = "Bhagyashri"
key = 4
cipher_text = transposition_encrypt(plain_text, key)
print("Plain Text :", plain_text)
print("Key        :", key)
print("Cipher Text:", cipher_text)
