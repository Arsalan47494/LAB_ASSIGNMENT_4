
# Task 2: RSA with PyCryptodome
# This task demonstrates real RSA implementation using a secure crypto library.

from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP

# Function to generate RSA keys, encrypt, and decrypt a message
def rsa_library_demo(message):
    # Generate a strong 2048-bit RSA key pair
    key = RSA.generate(2048)
    public_key = key.publickey()

    # Create RSA-OAEP cipher object for encryption
    cipher = PKCS1_OAEP.new(public_key)

    # Encrypt message (converted to bytes)
    encrypted = cipher.encrypt(message.encode())

    # Create RSA-OAEP cipher object for decryption
    decipher = PKCS1_OAEP.new(key)

    # Decrypt ciphertext
    decrypted = decipher.decrypt(encrypted).decode()

    return key, encrypted.hex(), decrypted

# Program test
if __name__ == "__main__":
    key, enc_hex, dec_msg = rsa_library_demo("Hello RSA")

    print("Generated 2048-bit RSA Key Pair")
    print("Encrypted Message (hex):", enc_hex)
    print("Decrypted Message:", dec_msg)
