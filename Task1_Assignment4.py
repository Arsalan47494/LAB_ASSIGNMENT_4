
# Task 1: Simple RSA Implementation (Without Libraries)
# This task demonstrates the mathematics behind RSA encryption.
# It uses small primes for simplicity and DOES NOT represent secure RSA.

# Function to compute GCD using Euclidean Algorithm
def gcd(a, b):
    # Continue until remainder becomes zero
    while b:
        a, b = b, a % b
    return a

# Function to compute modular inverse using Extended Euclidean Algorithm
def mod_inverse(e, phi):
    # Inner helper function for extended GCD
    def egcd(a, b):
        if a == 0:
            return (b, 0, 1)
        g, y, x = egcd(b % a, a)
        return (g, x - (b // a) * y, y)

    g, x, y = egcd(e, phi)
    return x % phi  # Return modular inverse

# RSA Key Generation using small primes
def generate_keys_simple():
    # Very small primes for demonstration only
    p = 61
    q = 53

    # Compute modulus n
    n = p * q

    # Euler's Totient Function phi(n)
    phi = (p - 1) * (q - 1)

    # Choose public exponent e (must be coprime with phi)
    e = 17

    # Compute private exponent d
    d = mod_inverse(e, phi)

    # Return public and private keys
    return (e, n), (d, n)

# Encrypt by converting characters to ASCII and applying formula: c = m^e mod n
def encrypt_simple(msg, pub):
    e, n = pub
    return [pow(ord(c), e, n) for c in msg]

# Decrypt by reversing: m = c^d mod n
def decrypt_simple(cipher, priv):
    d, n = priv
    return "".join([chr(pow(c, d, n)) for c in cipher])

# Program test
if __name__ == "__main__":
    pub, priv = generate_keys_simple()

    print("Public Key:", pub)
    print("Private Key:", priv)

    enc = encrypt_simple("Ali", pub)
    print("Encrypted:", enc)

    dec = decrypt_simple(enc, priv)
    print("Decrypted:", dec)
