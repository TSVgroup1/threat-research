# Phexia on macOS

[Read the investigation](https://tsvgroup.co/blog/phexia-macos-clickfix/)

## What changed on Polygon?

[View the transaction table](history.csv) · [Inspect the analysis](history_check.py) · [Browse historical indicators](indicators.csv)

Run `python3 history_check.py` from this directory. Rows 11–21 contain **11 writes and 9 distinct values**. None restored the value from row 10. The table uses stable identifiers for values. The row number preserves ordering when timestamps coincide.

## Can a file hash identify equivalent jobs?

Run `python3 compare.py` to compare seven inert property lists. [The script](compare.py) compares the bytes, parsed configuration, labels and arguments. [Reference output](results.txt) shows three pairs of equivalent configurations despite different file hashes. No job is installed.

## Evidence and limits

- MS · [Şahinoğlu’s published transaction history](https://bugrasahinoglu.com/posts/clickfix-etherhiding-macos/) supplies rows 0–25. The table covers May through September 2026.
- WS · [WithSecure’s Phexia analysis](https://www.withsecure.com/en/resources-hub/w-labs/phexia-macos-malware/) reports endpoint observations.
- AR · [Artemis Security](https://artemissecurity.com/blog/clickfix-polygon-blockchain-c2) documents a later contract history.

The indicators are historical. Validate them against current ownership and local telemetry before taking action.
