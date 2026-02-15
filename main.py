"""Simple XOR cipher - educational crypto example."""

def xor_encrypt(plaintext: str, key: str) -> bytes:
    """XOR encrypt plaintext with repeating key."""
    result = []
    for i, char in enumerate(plaintext):
        key_char = key[i % len(key)]
        result.append(ord(char) ^ ord(key_char))
    return bytes(result)

def xor_decrypt(ciphertext: bytes, key: str) -> str:
    """XOR decrypt ciphertext with repeating key."""
    result = []
    for i, byte in enumerate(ciphertext):
        key_char = key[i % len(key)]
        result.append(chr(byte ^ ord(key_char)))
    return ''.join(result)

if __name__ == "__main__":
    message = "Hello Solana!"
    key = "secret"
    encrypted = xor_encrypt(message, key)
    print(f"Encrypted: {encrypted.hex()}")
    decrypted = xor_decrypt(encrypted, key)
    print(f"Decrypted: {decrypted}")
