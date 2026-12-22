import math
import sys
import unittest
from unittest.mock import MagicMock, patch

# main.py imports the chat helpers at module level. Stub them during the import
# so these tests need no API client, credentials or network access.
with patch.dict(sys.modules, {"academy.chat": MagicMock()}):
    from main import calculate_pi


class TestCalculatePi(unittest.TestCase):
    def test_returns_float(self):
        self.assertIsInstance(calculate_pi(), float)

    def test_known_value(self):
        self.assertEqual(calculate_pi(), 3.14159)

    def test_matches_math_pi_to_5_decimals(self):
        self.assertEqual(calculate_pi(), round(math.pi, 5))

    def test_is_rounded_to_5_decimals(self):
        result = calculate_pi()
        self.assertEqual(result, round(result, 5))


if __name__ == "__main__":
    unittest.main()
