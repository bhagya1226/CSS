def encrypt(plaintext, key):
    ciphertext = ""
    for char in plaintext:
        if char.isalpha():
            # Preserve case
            base = ord('a') if char.islower() else ord('A')
            # Shift using numeric key
            encrypted_char = chr((ord(char) - base + key) % 26 + base)
            ciphertext += encrypted_char
        else:
            ciphertext += char  # spaces & symbols unchanged
    return ciphertext
# ---- Example ----
key = 3  # numeric key
plaintext = "Bhagyashri"

ciphertext = encrypt(plaintext, key)
print("Numeric Key :", key)
print("Plain Text  :", plaintext)
print("Cipher Text :", ciphertext)
