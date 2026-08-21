"""
Unit Tests for Network Asset & Interface Scanner
"""

import unittest
import re
from scanner.network import (
    get_primary_mac,
    get_network_interfaces,
    get_default_gateway_and_dns,
    collect_network_inventory
)

class TestNetworkModule(unittest.TestCase):

    def test_primary_mac_format(self):
        mac = get_primary_mac()
        self.assertIsInstance(mac, str)
        # Matches XX:XX:XX:XX:XX:XX format
        mac_pattern = r"^([0-9A-Fa-f]{2}[:-]){5}([0-9A-Fa-f]{2})$"
        self.assertTrue(bool(re.match(mac_pattern, mac)) or mac == "00:00:00:00:00:00")

    def test_get_network_interfaces(self):
        interfaces = get_network_interfaces()
        self.assertIsInstance(interfaces, list)
        self.assertGreater(len(interfaces), 0)
        first = interfaces[0]
        self.assertIn("interface_name", first)
        self.assertIn("is_up", first)
        self.assertIn("ipv4_address", first)
        self.assertIn("mac_address", first)

    def test_default_gateway_and_dns(self):
        gw_dns = get_default_gateway_and_dns()
        self.assertIn("default_gateway", gw_dns)
        self.assertIn("dns_servers", gw_dns)
        self.assertIsInstance(gw_dns["dns_servers"], list)

    def test_collect_network_inventory(self):
        inv = collect_network_inventory()
        self.assertIn("hostname", inv)
        self.assertIn("local_ipv4", inv)
        self.assertIn("primary_mac", inv)
        self.assertIn("interfaces", inv)
        self.assertTrue(len(inv["hostname"]) > 0)

if __name__ == "__main__":
    unittest.main()
