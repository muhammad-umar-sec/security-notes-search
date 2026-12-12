# DNS beaconing

## What it is
Malware checks in with its operator by querying the same domain at regular intervals, for example every 60 seconds. DNS is rarely blocked, so it makes a durable command channel. This is Application Layer Protocol: DNS (T1071.004).

## How to detect it
For each source host and domain, measure the gaps between queries. Take the median gap and calculate the share of gaps within a small tolerance of it. A high share, such as 80 percent within two seconds, means machine-like timing, which people browsing do not produce. Require a minimum number of queries first.

## Pitfalls
Approved monitoring tools also poll at perfectly regular intervals, so use an allowlist of known source and domain pairs and review it regularly. Beacons with random jitter look irregular and can be missed.
