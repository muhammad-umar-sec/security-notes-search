# Block cipher modes

## What it is
A block cipher such as AES encrypts fixed-size blocks, and the mode of operation decides how blocks are chained together.

## Modes
ECB encrypts each block independently, so identical plaintext blocks give identical ciphertext blocks and patterns leak. Never use it for real data. CBC XORs each plaintext block with the previous ciphertext block and needs a random initialisation vector, so patterns are hidden. A corrupted ciphertext block garbles that block and flips bits in the next one. GCM adds authentication, so tampering is detected, and it is the usual modern choice.

## Pitfalls
CBC alone gives confidentiality but no integrity. Reusing an initialisation vector or nonce weakens every mode, and is catastrophic in GCM.
