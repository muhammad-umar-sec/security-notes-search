# Symmetric and asymmetric encryption

## What it is
Symmetric encryption, such as AES, uses one shared secret key and is fast. Asymmetric encryption, such as RSA, uses a public and private key pair and is much slower, but it solves key distribution because the public key can be shared openly.

## Hybrid encryption
Real systems combine both. Generate a random AES key, encrypt the data with AES, then encrypt the AES key with the recipient's RSA public key using OAEP padding. The recipient decrypts the AES key with their private key and then decrypts the data. This gives speed for large files and safe key exchange.

## Pitfalls
Never use raw RSA without padding. Never reuse an initialisation vector with the same key. Protect the private key, since anyone holding it can decrypt.
