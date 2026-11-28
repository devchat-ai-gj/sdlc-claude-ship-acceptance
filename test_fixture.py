import unittest
from app import feature_enabled, feature_message, ready_status

class FixtureTest(unittest.TestCase):
    def test_feature_config(self):
        self.assertTrue(feature_enabled())

    def test_ready_status(self):
        self.assertEqual(ready_status(True), 200)

    def test_unready_status(self):
        self.assertEqual(ready_status(False), 503)

    def test_feature_message(self):
        self.assertEqual(feature_message(), "Feature ready")
