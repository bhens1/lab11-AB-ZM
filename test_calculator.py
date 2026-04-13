# https://github.com/yourusername/lab11-XX-XX
#Aadi Bhensdadia and Zhendi Ma
import unittest
import math
from calculator import add, subtract, mul, div, logarithm, exp, hypotenuse, square_root

class TestCalculator(unittest.TestCase):

    def test_add(self):
        self.assertEqual(add(2, 3), 5)
        self.assertEqual(add(-1, 1), 0)

    def test_subtract(self):
        self.assertEqual(subtract(10, 4), 6)
        self.assertEqual(subtract(0, 5), -5)

    def test_multiply(self):
        self.assertEqual(mul(3, 4), 12)
        self.assertEqual(mul(-2, 5), -10)
        self.assertEqual(mul(0, 99), 0)

    def test_divide(self):
        self.assertEqual(div(10, 2), 5)
        self.assertEqual(div(-9, 3), -3)

    def test_divide_by_zero(self):
        self.assertRaises(ValueError, div, 10, 0)

    def test_logarithm(self):
        self.assertAlmostEqual(logarithm(math.e), 1)
        self.assertAlmostEqual(logarithm(100, 10), 2)

    def test_log_invalid_argument(self):
        self.assertRaises(ValueError, logarithm, 0)
        self.assertRaises(ValueError, logarithm, -5)

    def test_log_invalid_base(self):
        self.assertRaises(ValueError, logarithm, 10, -1)
        self.assertRaises(ValueError, logarithm, 10, 0)

    def test_sqrt(self):
        self.assertAlmostEqual(square_root(9), 3)
        self.assertAlmostEqual(square_root(2), math.sqrt(2))

    def test_hypotenuse(self):
        self.assertAlmostEqual(hypotenuse(3, 4), 5)
        self.assertAlmostEqual(hypotenuse(5, 12), 13)


def run_unit_tests():
    print("Running test suite...")
    loader = unittest.TestLoader()
    suite = loader.loadTestsFromTestCase(TestCalculator)
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    if result.wasSuccessful():
        print("All tests passed!")


if __name__ == "__main__":
    run_unit_tests()