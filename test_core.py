import unittest
from core import audit_regex

class TestRedos(unittest.TestCase):
    def test_detects_nested_quantifier(self):
        bad = audit_regex(r"(a+)+$")
        self.assertFalse(bad["safe"])
        good = audit_regex(r"^[a-z0-9_-]{3,20}$")
        self.assertTrue(good["safe"])

if __name__ == "__main__":
    unittest.main()
