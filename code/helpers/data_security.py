import base64
import hashlib
import os

from cryptography.hazmat.primitives.ciphers.aead import AESGCM


class AESCipher:
    def __init__(self, password: str):
        # Preserve your existing behavior:
        # derive a 32-byte AES key from a password
        self.key = hashlib.sha256(password.encode()).digest()

    def encrypt(self, plaintext: str) -> str:
        nonce = os.urandom(12)  # GCM standard nonce size

        aes = AESGCM(self.key)
        ciphertext = aes.encrypt(
            nonce,
            plaintext.encode("utf-8"),
            None
        )

        # Store nonce + ciphertext+tag together
        return base64.b64encode(nonce + ciphertext).decode("utf-8")

    def decrypt(self, encrypted: str) -> str:
        data = base64.b64decode(encrypted)

        nonce = data[:12]
        ciphertext = data[12:]

        aes = AESGCM(self.key)
        plaintext = aes.decrypt(
            nonce,
            ciphertext,
            None
        )

        return plaintext.decode("utf-8")


# Usage
key = "mysecretpassword"

cipher = AESCipher(key)

encrypted = cipher.encrypt("Hello World")
print("Encrypted:", encrypted)

decrypted = cipher.decrypt(encrypted)
print("Decrypted:", decrypted)