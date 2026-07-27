# claudev-pr-test

A simple implementation of a XOR cipher designed as an educational example for basic cryptography.

## Description

This repository provides a lightweight Python utility to encrypt and decrypt text using a repeating-key XOR cipher. While XOR ciphers are not secure for production-level encryption, they serve as an excellent introduction to bitwise operations and symmetric encryption concepts.

## Installation

No external dependencies are required. Ensure you have Python 3.x installed on your system.

```bash
git clone https://github.com/0xrinegade/claudev-pr-test.git
cd claudev-pr-test
```

## Usage

You can use the module by importing the `xor_encrypt` and `xor_decrypt` functions into your own Python scripts.

### Example

```python
from main import xor_encrypt, xor_decrypt

message = "Hello World!"
key = "secret_key"

# Encrypt
encrypted = xor_encrypt(message, key)
print(f"Encrypted (hex): {encrypted.hex()}")

# Decrypt
decrypted = xor_decrypt(encrypted, key)
print(f"Decrypted: {decrypted}")
```

### Running the Demo
To run the built-in demonstration, simply execute the `main.py` file:

```bash
python main.py
```
