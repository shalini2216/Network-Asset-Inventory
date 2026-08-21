"""
Unit Tests for System & Hardware Information Collector
"""

import unittest
from scanner.core import get_os_info, get_cpu_info, get_memory_info, get_disk_info, collect_system_summary

class TestCoreModule(unittest.TestCase):

    def test_get_os_info_structure(self):
        info = get_os_info()
        self.assertIsInstance(info, dict)
        self.assertIn("system", info)
        self.assertIn("architecture", info)
        self.assertIn("python_version", info)
        self.assertTrue(len(info["system"]) > 0)

    def test_get_cpu_info_structure(self):
        cpu = get_cpu_info()
        self.assertIsInstance(cpu, dict)
        self.assertIn("physical_cores", cpu)
        self.assertIn("logical_cores", cpu)
        self.assertGreaterEqual(cpu["logical_cores"], 1)
        self.assertIn("total_utilization_percent", cpu)

    def test_get_memory_info_structure(self):
        mem = get_memory_info()
        self.assertIsInstance(mem, dict)
        self.assertIn("ram_total", mem)
        self.assertIn("ram_percent", mem)
        self.assertIsInstance(mem["ram_percent"], (int, float))

    def test_get_disk_info_structure(self):
        disks = get_disk_info()
        self.assertIsInstance(disks, list)
        self.assertGreater(len(disks), 0)
        first_disk = disks[0]
        self.assertIn("mountpoint", first_disk)
        self.assertIn("total", first_disk)

    def test_collect_system_summary(self):
        summary = collect_system_summary()
        self.assertIn("timestamp", summary)
        self.assertIn("os_info", summary)
        self.assertIn("cpu_info", summary)
        self.assertIn("memory_info", summary)
        self.assertIn("disk_info", summary)

if __name__ == "__main__":
    unittest.main()
