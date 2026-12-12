# Digital signatures

## What it is
A digital signature proves who produced a message and that it has not been changed. The sender hashes the message and signs the hash with their private key. Anyone with the matching public key can verify the signature.

## How it is used
With RSA, use a modern padding scheme such as PSS together with SHA-256. Verification passes for the original file and fails if even one byte changes, which shows integrity, authenticity and non-repudiation. Signing is different from encryption: a signature does not hide the content.

## Pitfalls
Signing proves possession of the private key, so the public key must come from a trusted source, usually a certificate. A leaked private key lets anyone sign as the owner.
