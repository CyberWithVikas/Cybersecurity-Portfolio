from Crypto.Cipher import AES
from Crypto.Util.Padding import pad

# ---------------------------------------
# Secret Key
# Must be 16, 24, or 32 bytes
# ---------------------------------------

key = b"1234567890abcdef"


# ---------------------------------------
# Take plaintext from user
# ---------------------------------------

plaintext = input("Enter text to encrypt: ")

print("\nOriginal Text:")
print(plaintext)


# ---------------------------------------
# Convert text to bytes
# ---------------------------------------

plaintext_bytes = plaintext.encode("utf-8")


# ---------------------------------------
# Add PKCS#7 padding
# ---------------------------------------

padded_text = pad(plaintext_bytes, AES.block_size)


# ---------------------------------------
# AES-ECB Encryption
# ---------------------------------------

cipher = AES.new(key, AES.MODE_ECB)

ciphertext = cipher.encrypt(padded_text)


# ---------------------------------------
# Convert ciphertext to HEX
# ---------------------------------------

encrypted_text = ciphertext.hex()


# ---------------------------------------
# Display result
# ---------------------------------------

print("\nEncrypted Text:")
print(encrypted_text)


# ---------------------------------------
# Save encrypted text to file
# ---------------------------------------

with open("encrypted.txt", "a") as file:
    file.write(encrypted_text)

print("\nEncrypted text saved to encrypted.txt")