import unittest
from agrivision.core import *
class CoreTests(unittest.TestCase):
    def test_coverage(self):
        regions=tiles(100,77,32,.25)
        self.assertTrue(all(any(a<=x<c and b<=y<d for a,b,c,d in regions) for x in range(100) for y in range(77)))
    def test_small(self): self.assertEqual(tiles(10,20),[(0,0,10,20)])
    def test_nms(self):
        self.assertEqual(len(nms([Detection((0,0,10,10),.9,0),Detection((0,0,10,10),.8,0),Detection((0,0,10,10),.7,1)])),2)
