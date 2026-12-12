# Log sources cheat sheet

## Windows
Sysmon Event ID 1 records process creation, 3 network connections, 11 file creation and 13 registry value changes. Windows Security Event 4624 is a successful logon and 4625 is a failed logon.

## Linux
The authentication log, auth.log, records sshd events such as failed and accepted passwords, sudo use and su sessions. A line shows the time, host, process, user and source address.

## Network
DNS logs, for example Zeek style, record the time, source, queried name and response code. Packet captures can be filtered in Wireshark, and Suricata raises alerts from network rules.

## Tip
Correlate sources. The same event seen in two independent logs, such as a download in both Sysmon and a packet capture, raises confidence.
