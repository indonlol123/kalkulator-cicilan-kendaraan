import unittest
from main import cicilan
class T(unittest.TestCase):
    def test_cicilan(self):
        dp,pokok,angs=cicilan(20000000,20,10,12); self.assertEqual(dp,4000000); self.assertAlmostEqual(angs,17600000/12)
if __name__=="__main__": unittest.main()
