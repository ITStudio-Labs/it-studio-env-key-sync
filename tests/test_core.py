import unittest,tempfile
from pathlib import Path
from core import keys,diff,create,report
class Tests(unittest.TestCase):
 def test_keys(self):self.assertEqual(keys('export A="secret # x"\n# test\nB=2'),['A','B'])
 def test_diff(self):self.assertEqual(diff('A=x\nB=y','A=z\nC=w'),(['B'],['C']))
 def test_duplicate(self):
    with self.assertRaises(ValueError):keys('A=1\nA=2')
 def test_multiline(self):
    with self.assertRaises(ValueError):keys('A="hello\nworld"')
 def test_create(self):
    with tempfile.TemporaryDirectory() as d:
      p=Path(d);a=p/'template';b=p/'local';out=p/'new'
      a.write_text('A=template-secret\nB=template-secret');b.write_text('A=live-secret')
      self.assertNotIn('secret',report(a,b));self.assertNotIn('secret',create(a,b,out));self.assertEqual(out.read_text(),'A=live-secret\nB=\n')
      with self.assertRaises(FileExistsError):create(a,b,out)
