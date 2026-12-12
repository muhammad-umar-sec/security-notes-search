# False positive tuning

## What it is
A false positive is an alert on legitimate activity. Too many of them train analysts to ignore alerts and hide real attacks.

## How to tune a detection
Start with a broad first version, then review every alert against known-good activity. For each false positive, find the specific reason it fired and add a condition that removes it, rather than only raising a threshold. Measure precision, which is true alerts divided by all alerts, before and after. Validate that every known attack is still detected.

## Pitfalls
Allowlists go stale, so give each entry an owner and a review date. Narrower rules miss variants, so record what the tuned rule no longer covers. Precision measured on a small labelled dataset is not a production guarantee, so pilot in monitor-only mode first.
