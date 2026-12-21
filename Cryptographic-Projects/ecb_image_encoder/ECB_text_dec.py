from Crypto.Cipher import AES
from Crypto.Util.Padding import unpad


# ---------------------------------------
# Same Secret Key
# ---------------------------------------

key = b"1234567890abcdef"


# ---------------------------------------
# Read encrypted text
# ---------------------------------------

with open("encrypted.txt", "r") as file:
    encrypted_text = file.read().strip()


print("Encrypted Text:")
print(encrypted_text)


# ---------------------------------------
# Convert HEX back to bytes
# ---------------------------------------

ciphertext = bytes.fromhex(encrypted_text)


# ---------------------------------------
# AES-ECB Decryption
# ---------------------------------------

cipher = AES.new(key, AES.MODE_ECB)

decrypted_padded = cipher.decrypt(ciphertext)


# ---------------------------------------
# Remove PKCS#7 padding
# ---------------------------------------

plaintext_bytes = unpad(
    decrypted_padded,
    AES.block_size
)


# ---------------------------------------
# Convert bytes to text
# ---------------------------------------

plaintext = plaintext_bytes.decode("utf-8")


# ---------------------------------------
# Display original text
# ---------------------------------------

print("\nDecrypted Text:")
print(plaintext)