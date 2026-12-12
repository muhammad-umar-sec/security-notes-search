# Masquerading with look-alike executables

## What it is
Attackers name malware after a trusted system file so it blends in, for example svhost.exe instead of svchost.exe. This is Masquerading: Match Legitimate Name or Location (T1036.005).

## How to detect it
Check the file name against known system binaries and their expected locations. The genuine svchost.exe lives in the System32 folder, not in a user profile or AppData. Alert on near-matches of system process names, on system process names running from unusual paths, and on unusual parents. File hashes help confirm a binary is not the legitimate one.

## Pitfalls
A simple name list misses new disguises. Combine name, path, parent process and signature checks.
