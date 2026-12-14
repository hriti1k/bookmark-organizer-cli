import unittest
from app import add,search
class Test(unittest.TestCase):
    def test_add_search(self):
        x=add([],'Java Docs','https://example.com','study');self.assertEqual(search(x,'STUDY'),x)
        with self.assertRaises(ValueError):add(x,'again','https://example.com','x')
    def test_invalid(self):
        with self.assertRaises(ValueError):add([],'x','file:///tmp/a','')
