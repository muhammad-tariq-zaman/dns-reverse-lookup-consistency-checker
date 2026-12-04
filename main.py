"""Check forward and reverse DNS agree, from a CSV.

Usage: python3 main.py sample-hosts.csv
The CSV holds: ip, forward_hostname, reverse_hostname. A host is a
MATCH when the reverse hostname equals the forward hostname, a
MISMATCH when they differ, and MISSING when no reverse (PTR) record
is recorded. Problems come first, then matches.
"""
import argparse
import csv


def load_hosts(path):
    hosts = []
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            hosts.append({
                "ip": row["ip"],
                "forward_hostname": row["forward_hostname"],
                "reverse_hostname": (row.get("reverse_hostname") or "").strip(),
            })
    return hosts


def check_host(host):
    reverse = host["reverse_hostname"]
    if not reverse:
        return ("MISSING", "no reverse (PTR) record")
    if reverse == host["forward_hostname"]:
        return ("MATCH", "")
    return ("MISMATCH", f"reverse is {reverse}")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", help="hosts CSV file")
    args = parser.parse_args(argv)
    hosts = load_hosts(args.path)
    results = [(h, *check_host(h)) for h in hosts]
    order = {"MISMATCH": 0, "MISSING": 1, "MATCH": 2}
    results.sort(key=lambda r: (order[r[1]], r[0]["ip"]))
    print(f"Reverse DNS consistency: {len(results)} hosts")
    for host, verdict, detail in results:
        if detail:
            print(f"{host['ip']} ({host['forward_hostname']}): {verdict} - {detail}")
        else:
            print(f"{host['ip']} ({host['forward_hostname']}): {verdict}")
    problems = sum(1 for _, v, _ in results if v != "MATCH")
    print(f"{problems} of {len(results)} hosts have inconsistent reverse DNS.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
