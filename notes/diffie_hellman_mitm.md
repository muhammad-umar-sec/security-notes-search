# Diffie-Hellman and man-in-the-middle attacks

## What it is
Diffie-Hellman lets two parties agree a shared secret over an open channel. Each picks a private value, publishes a public value derived from it, and combines the other side's public value with their own private value. Both arrive at the same secret, which an eavesdropper cannot easily compute.

## The man-in-the-middle problem
Plain Diffie-Hellman has no authentication. An attacker can sit between the parties, run one exchange with each, and relay traffic while reading it. Each victim thinks they share a secret with the other, but they actually share it with the attacker.

## Defence
Authenticate the exchanged values, for example with digital signatures and certificates, as TLS does.
