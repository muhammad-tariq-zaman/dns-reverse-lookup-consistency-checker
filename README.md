# dns-reverse-lookup-consistency-checker

Check forward vs reverse DNS agree from a CSV: MATCH, MISMATCH or MISSING PTR record.

Sample input is included (sample-hosts.csv).

## How to run

```sh
python3 main.py sample-hosts.csv
```

## Example output

```
Reverse DNS consistency: 4 hosts
192.168.1.11 (db01.company.local): MISMATCH - reverse is db01-old.company.local
192.168.1.12 (mail01.company.local): MISSING - no reverse (PTR) record
192.168.1.10 (web01.company.local): MATCH
192.168.1.13 (app01.company.local): MATCH
2 of 4 hosts have inconsistent reverse DNS.
```

Standard library only. Run the tests with `python3 -m unittest discover`.
