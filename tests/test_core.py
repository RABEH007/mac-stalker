import ipaddress
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from stalker import scanner  # noqa: E402
from stalker.oui import OuiDB, is_locally_administered, normalize_mac  # noqa: E402


class MacNormalizationTests(unittest.TestCase):
    def test_accepts_common_formats(self):
        self.assertEqual(normalize_mac("aa:bb:cc:dd:ee:ff"), "AABBCCDDEEFF")
        self.assertEqual(normalize_mac("AA-BB-CC-DD-EE-FF"), "AABBCCDDEEFF")
        self.assertEqual(normalize_mac("aabb.ccdd.eeff"), "AABBCCDDEEFF")
        self.assertEqual(normalize_mac("aabbccddeeff"), "AABBCCDDEEFF")

    def test_rejects_invalid(self):
        self.assertIsNone(normalize_mac(""))
        self.assertIsNone(normalize_mac("aa:bb:cc"))
        self.assertIsNone(normalize_mac("zz:bb:cc:dd:ee:ff"))

    def test_locally_administered(self):
        self.assertTrue(is_locally_administered("02:11:22:33:44:55"))
        self.assertTrue(is_locally_administered("aa:bb:cc:dd:ee:ff"))
        self.assertFalse(is_locally_administered("a4:5e:60:12:34:56"))


class OuiTests(unittest.TestCase):
    def setUp(self):
        handle = tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False, encoding="utf-8")
        handle.write("# comment\nA1B2C3,Apple, Inc.\n000001,XEROX CORPORATION\nBADLINE\n")
        handle.close()
        self.path = handle.name
        self.db = OuiDB(self.path)

    def tearDown(self):
        os.unlink(self.path)

    def test_lookup_known_vendor(self):
        self.assertEqual(self.db.lookup("a1:b2:c3:00:00:01"), "Apple, Inc.")
        self.assertEqual(len(self.db), 2)

    def test_unknown_vendor(self):
        self.assertIsNone(self.db.lookup("00:11:22:33:44:55"))

    def test_random_mac_is_flagged(self):
        self.assertEqual(self.db.lookup("02:11:22:33:44:55"), "خاص (MAC عشوائي)")


class NeighborParsingTests(unittest.TestCase):
    def test_parse_ip_neigh(self):
        output = """
        192.168.1.1 dev wlan0 lladdr AA:BB:CC:DD:EE:FF REACHABLE
        192.168.1.2 dev wlan0 lladdr 11:22:33:44:55:66 STALE
        192.168.1.3 dev wlan0  FAILED
        """
        parsed = scanner.parse_neigh(output)
        self.assertEqual(set(parsed), {"192.168.1.1", "192.168.1.2"})
        self.assertEqual(parsed["192.168.1.1"]["mac"], "AABBCCDDEEFF")
        self.assertEqual(parsed["192.168.1.2"]["state"], "STALE")

    def test_parse_proc_net_arp(self):
        output = (
            "IP address       HW type     Flags       HW address            Mask     Device\n"
            "192.168.1.1      0x1         0x2         aa:bb:cc:dd:ee:ff     *        wlan0\n"
            "192.168.1.9      0x1         0x0         00:00:00:00:00:00     *        wlan0\n"
        )
        parsed = scanner.parse_arp(output)
        self.assertEqual(set(parsed), {"192.168.1.1"})
        self.assertEqual(parsed["192.168.1.1"]["mac"], "AABBCCDDEEFF")


class HostEnumerationTests(unittest.TestCase):
    def test_slash_30(self):
        hosts = scanner.network_hosts(ipaddress.ip_network("192.168.1.0/30"))
        self.assertEqual(hosts, ["192.168.1.1", "192.168.1.2"])

    def test_slash_24(self):
        hosts = scanner.network_hosts(ipaddress.ip_network("192.168.1.0/24"))
        self.assertEqual(len(hosts), 254)
        self.assertEqual(hosts[0], "192.168.1.1")
        self.assertEqual(hosts[-1], "192.168.1.254")

    def test_large_network_is_rejected(self):
        with self.assertRaises(scanner.ScanError):
            scanner.network_hosts(ipaddress.ip_network("10.0.0.0/16"))


if __name__ == "__main__":
    unittest.main()
