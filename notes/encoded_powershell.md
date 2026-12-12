# Encoded PowerShell launched by Office

## What it is
Phishing documents with macros often start powershell.exe with an encoded command, meaning a Base64 string passed with the -EncodedCommand switch (or -enc). This maps to PowerShell (T1059.001) and Obfuscated Files or Information (T1027).

## How to detect it
Use process creation telemetry such as Sysmon Event ID 1. Alert when the parent image is WINWORD.EXE or EXCEL.EXE, the child is powershell.exe, and the command line contains an encoded-command switch. Decode the Base64 text as UTF-16LE to read the real command.

## Pitfalls
Requiring only the Office parent produces false positives from approved scripts that run with -File. Requiring both the parent and the encoded switch is more precise, but it misses malicious Office children that use plain commands, so keep a low-severity hunt for those.
