# Registry Run key persistence

## What it is
Windows starts programs listed under the Run registry keys, such as HKCU\Software\Microsoft\Windows\CurrentVersion\Run, every time a user logs on. Attackers add a value so their malware survives a reboot. The technique is Registry Run Keys (T1547.001).

## How to detect it
Watch registry value set events (Sysmon Event ID 13) for new values under the Run and RunOnce keys. Pay attention to values that point into user-writable folders such as AppData, and to reg.exe or PowerShell creating the value. A name that imitates a trusted product, such as a cloud storage client, is a warning sign.

## Pitfalls
Many legitimate programs add Run values during installation. Compare against a software baseline and look at the parent process.
