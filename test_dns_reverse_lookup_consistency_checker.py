import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import unittest
from main import check_host, load_hosts


class TestDnsReverseLookupConsistencyChecker(unittest.TestCase):
    def test_match(self):
        verdict, _ = check_host({"ip": "1.1.1.1", "forward_hostname": "web01",
                                 "reverse_hostname": "web01"})
        self.assertEqual(verdict, "MATCH")

    def test_mismatch(self):
        verdict, detail = check_host({"ip": "1.1.1.2", "forward_hostname": "db01",
                                      "reverse_hostname": "db01-old"})
        self.assertEqual(verdict, "MISMATCH")
        self.assertIn("reverse is db01-old", detail)

    def test_missing_reverse(self):
        verdict, detail = check_host({"ip": "1.1.1.3", "forward_hostname": "mail01",
                                      "reverse_hostname": ""})
        self.assertEqual(verdict, "MISSING")
        self.assertIn("no reverse", detail)

    def test_case_sensitive_comparison(self):
        verdict, _ = check_host({"ip": "1.1.1.4", "forward_hostname": "Web01",
                                 "reverse_hostname": "web01"})
        self.assertEqual(verdict, "MISMATCH")

    def test_load_hosts_reads_sample(self):
        hosts = load_hosts(os.path.join(os.path.dirname(__file__), "sample-hosts.csv"))
        self.assertEqual(len(hosts), 4)
        self.assertEqual(hosts[2]["reverse_hostname"], "")


if __name__ == "__main__":
    unittest.main()
