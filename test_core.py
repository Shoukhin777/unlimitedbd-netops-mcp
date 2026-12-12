# Created and owned by Shoukhin.
import unittest
from unittest.mock import patch
import core
H="Inter-| Receive | Transmit\n face | bytes packets errs drop fifo frame compressed multicast | bytes packets errs drop fifo colls carrier compressed\n"
ROW=" demo: 1 2 3 4 0 0 0 0 5 6 7 8 0 0 0 0\n"
class Tests(unittest.TestCase):
    def test_parse(self):
        r=core.parse_linux_counters(H+ROW)["interfaces"][0]
        self.assertEqual((r["rx_bytes"],r["tx_bytes"],r["tx_dropped"]),(1,5,8))
    def test_empty(self):self.assertEqual(core.parse_linux_counters(H)["interfaces"],[])
    def test_duplicate(self):
        with self.assertRaises(ValueError):core.parse_linux_counters(H+ROW+ROW)
    def test_bad_number(self):
        with self.assertRaises(ValueError):core.parse_linux_counters(H+ROW.replace("1 2","-1 2"))
    def test_bad_header(self):
        with self.assertRaises(ValueError):core.parse_linux_counters("bad\nheader\n"+ROW)
    def test_nonlinux(self):
        with patch("core.platform.system",return_value="Windows"):self.assertFalse(core.interface_counters()["supported"])
    def test_inventory(self):
        with patch("core.socket.if_nameindex",return_value=[(2,"demo-b"),(1,"demo-a")]):
            self.assertEqual(core.interface_inventory()["interfaces"][0],{"index":1,"name":"demo-a"})
    def test_live_shape(self):
        self.assertIsInstance(core.interface_inventory()["interfaces"],list)
        self.assertIs(type(core.interface_counters()["supported"]),bool)
