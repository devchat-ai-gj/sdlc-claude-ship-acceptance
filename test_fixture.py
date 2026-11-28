import unittest
from app import feature_enabled, ready_status

class FixtureTest(unittest.TestCase):
    def test_feature_config(self):
        self.assertTrue(feature_enabled())

    def test_ready_status(self):
        self.assertEqual(ready_status(True), 200)

    def test_unready_status(self):
        self.assertEqual(ready_status(False), 503)

    def test_boolean_database_signal(self):
        self.assertEqual(ready_status(bool(1)), 200)
