"""
Unit Tests for Multi-Format Exporter Module
"""

import os
import json
import tempfile
import unittest
from scanner.core import collect_system_summary
from scanner.network import collect_network_inventory
from scanner.exporter import (
    export_to_json,
    export_to_txt,
    export_to_csv,
    export_to_markdown,
    export_to_html
)

class TestExporterModule(unittest.TestCase):

    def setUp(self):
        self.test_dir = tempfile.mkdtemp()
        self.sample_data = {
            "metadata": {
                "scanner": "Test Scanner",
                "version": "1.0.0",
                "scan_timestamp": "2026-08-20 12:00:00",
                "auditor": "Unit Tester"
            },
            "system": collect_system_summary(),
            "network": collect_network_inventory()
        }

    def test_export_json(self):
        out_path = os.path.join(self.test_dir, "test.json")
        res = export_to_json(self.sample_data, out_path)
        self.assertTrue(os.path.exists(res))
        with open(res, "r", encoding="utf-8") as f:
            data = json.load(f)
        self.assertEqual(data["metadata"]["scanner"], "Test Scanner")

    def test_export_txt(self):
        out_path = os.path.join(self.test_dir, "test.txt")
        res = export_to_txt(self.sample_data, out_path)
        self.assertTrue(os.path.exists(res))
        with open(res, "r", encoding="utf-8") as f:
            content = f.read()
        self.assertIn("SECURE NETWORK ASSET INVENTORY", content)

    def test_export_csv(self):
        out_path = os.path.join(self.test_dir, "test.csv")
        res = export_to_csv(self.sample_data, out_path)
        self.assertTrue(os.path.exists(res))
        with open(res, "r", encoding="utf-8") as f:
            content = f.read()
        self.assertIn("ScanTimestamp", content)
        self.assertIn("InterfaceName", content)

    def test_export_markdown(self):
        out_path = os.path.join(self.test_dir, "test.md")
        res = export_to_markdown(self.sample_data, out_path)
        self.assertTrue(os.path.exists(res))
        with open(res, "r", encoding="utf-8") as f:
            content = f.read()
        self.assertIn("# 🛡️ Secure Network Asset Inventory", content)

    def test_export_html(self):
        out_path = os.path.join(self.test_dir, "test.html")
        res = export_to_html(self.sample_data, out_path)
        self.assertTrue(os.path.exists(res))
        with open(res, "r", encoding="utf-8") as f:
            content = f.read()
        self.assertIn("<!DOCTYPE html>", content)
        self.assertIn("NetAsset", content)

if __name__ == "__main__":
    unittest.main()
