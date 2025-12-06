
# Task 3: Digital Signature
# Demonstrates how RSA digital signatures work using hashing and signing.

from Crypto.PublicKey import RSA
from Crypto.Signature import pkcs1_15
from Crypto.Hash import SHA256

def digital_signature_demo(message):
    # Generate a new RSA key pair
    key = RSA.generate(2048)
    public_key = key.publickey()

    # Hash the original message using SHA256
    hash_obj = SHA256.new(message.encode())

    # Sign the hash using the private key
    signature = pkcs1_15.new(key).sign(hash_obj)

    # Verification of original message
    try:
        pkcs1_15.new(public_key).verify(hash_obj, signature)
        original_status = True  # Signature valid
    except:
        original_status = False

    # Create a slightly modified message
    modified_hash = SHA256.new((message + "X").encode())

    # Verification of modified message should fail
    try:
        pkcs1_15.new(public_key).verify(modified_hash, signature)
        modified_status = True
    except:
        modified_status = False  # Fails as expected

    return signature.hex(), original_status, modified_status

# Program test
if __name__ == "__main__":
    sign_hex, ok1, ok2 = digital_signature_demo("Important Message")

    print("Digital Signature (hex):", sign_hex)
    print("Original Message Verified?:", ok1)
    print("Modified Message Verified?:", ok2)
