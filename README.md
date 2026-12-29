# Price Release Guard · Demo

A simple catalogue change can be dangerous even when the CSV imports cleanly. In this example, `0042` and `42` are different SKUs: one has a planned 10% discount, the other accidentally loses 90% of its price. A release gate should block the second one.

**Try it locally:** `python3 demo.py` (or `py -3 demo.py` on Windows). No packages, logins, or store credentials. The example uses fictional prices. The demonstration is intentionally limited to GBP and built-in example rows. It changes no storefront or prices.

The separate full package handles actual CSV exports, ten currencies, duplicates, additions and removals, separate increase/decrease limits, machine-readable reporting and CI exit codes. It is not included in this repository. Paid checkout is not yet available.

ADRIAN GLOBAL AI TAPCIUC
