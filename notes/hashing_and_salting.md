# Hashing and salting

## What it is
A hash function such as SHA-256 turns data of any size into a fixed-length digest. It is one-way, and any change to the input produces a very different digest. Hashes check integrity but they do not encrypt.

## How it is used
Storing passwords: keep a salted hash, not the password. A salt is a random value added before hashing so identical passwords give different digests and precomputed tables become useless. Use a slow password-hashing function such as bcrypt, scrypt or Argon2 rather than a fast hash. File integrity: record a hash before analysis and compare it later to show the evidence did not change.

## Pitfalls
Plain unsalted fast hashes are easy to crack with wordlists. Hashes of files prove integrity, not authorship.
