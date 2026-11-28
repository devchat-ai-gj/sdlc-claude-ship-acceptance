import unittest
from app import checkout_total, feature_enabled, ready_status

class FixtureTest(unittest.TestCase):
    def test_feature_config(self):
        self.assertTrue(feature_enabled())

    def test_ready_status(self):
        self.assertEqual(ready_status(True), 200)

    def test_unready_status(self):
        self.assertEqual(ready_status(False), 503)

    def test_checkout_total_contract(self):
        self.assertEqual(checkout_total(120, 3), "Total: 360 cents")
