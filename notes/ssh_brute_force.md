# SSH brute force

## What it is
An attacker guesses passwords for SSH accounts, often trying many usernames from one or a few source addresses. MITRE ATT&CK lists it as Brute Force (T1110), with Password Guessing (T1110.001) and Password Spraying (T1110.003) as common variants.

## How to detect it
In Linux auth logs, count failed password events per source address inside a short window, for example ten failures in five minutes. Report how many distinct usernames were tried, because many usernames from one source suggests spraying. Count failures only. Counting successful logins as well produces alerts on routine administrator access.

## Pitfalls
Slow or distributed attacks stay under a fixed threshold. Always check for a successful login from the same source after a burst of failures, because that is the event that matters most.
