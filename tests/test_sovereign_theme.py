import unittest
from scripts.validate_sovereign_theme import validate
class SovereignThemeTests(unittest.TestCase):
    def test_mobile_public_window_and_legacy_contract(self):
        self.assertEqual(validate(),20)
if __name__=="__main__": unittest.main()
