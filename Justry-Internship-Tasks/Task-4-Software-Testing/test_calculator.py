"""
Unit Test Suite for Advanced Calculator
=======================================

Comprehensive test suite verifying normal inputs, edge cases, 
exceptions, and state management of the AdvancedCalculator class.

Framework: standard library `unittest`
Author: Justry Intern
"""

import unittest
import math
from calculator import AdvancedCalculator

class TestAdvancedCalculator(unittest.TestCase):
    """
    Test cases for the AdvancedCalculator module.
    """

    def setUp(self):
        """
        Method automatically called before each individuall test function.
        Re-initializes the calculator ensuring state is fresh.
        """
        self.calc = AdvancedCalculator()

    # --- Basic Arithmetic Tests ---

    def test_add_positive_integers(self):
        """Test simple positive integer addition."""
        self.assertEqual(self.calc.add(2, 3), 5.0)

    def test_add_negative_and_floats(self):
        """Test negative floats."""
        self.assertAlmostEqual(self.calc.add(-2.5, 5.2), 2.7, places=5)

    def test_subtract_large_numbers(self):
        """Test subtraction."""
        self.assertEqual(self.calc.subtract(1000000, 1), 999999.0)

    def test_multiply_by_zero(self):
        """Test basic multiplication properties."""
        self.assertEqual(self.calc.multiply(100, 0), 0.0)

    def test_multiply_floats(self):
        """Test float accuracy in multiplication."""
        self.assertAlmostEqual(self.calc.multiply(2.5, 4.0), 10.0, places=5)

    def test_divide_normal(self):
        """Test standard division."""
        self.assertEqual(self.calc.divide(10, 2), 5.0)

    def test_divide_recurring(self):
        """Test recurring fraction division."""
        self.assertAlmostEqual(self.calc.divide(10, 3), 3.3333333, places=6)

    # --- Exception Handling Tests ---

    def test_divide_by_zero_raises_error(self):
        """Ensure dividing by zero raises the specific ValueError."""
        with self.assertRaises(ValueError) as context:
            self.calc.divide(10, 0)
        self.assertTrue("Cannot divide by zero" in str(context.exception))

    def test_square_root_negative_raises_error(self):
        """Ensure square root of negative numbers is blocked."""
        with self.assertRaises(ValueError):
            self.calc.square_root(-4)

    def test_power_complex_raises_error(self):
        """Ensure raising negative base to fractional exponent is blocked."""
        with self.assertRaises(ValueError):
            self.calc.power(-2, 0.5)

    def test_list_average_empty_raises_error(self):
        """Attempting to average an empty list should fail safely."""
        with self.assertRaises(ValueError):
            self.calc.list_average([])

    # --- Advanced Operations Tests ---

    def test_power_standard(self):
        self.assertEqual(self.calc.power(2, 3), 8.0)
        
    def test_power_zero_exponent(self):
        self.assertEqual(self.calc.power(5, 0), 1.0)
        
    def test_square_root_standard(self):
        self.assertEqual(self.calc.square_root(16), 4.0)

    def test_list_average(self):
        self.assertEqual(self.calc.list_average([10, 20, 30, 40]), 25.0)

    def test_list_median_odd(self):
        self.assertEqual(self.calc.list_median([1, 5, 3, 2, 4]), 3.0)

    def test_list_median_even(self):
        self.assertEqual(self.calc.list_median([1, 4, 3, 2]), 2.5)

    # --- State Management Tests ---

    def test_history_tracking(self):
        """Ensure operations are logged internally correctly."""
        self.calc.add(1, 1)
        self.calc.multiply(2, 3)
        history = self.calc.get_history()
        
        self.assertEqual(len(history), 2)
        self.assertTrue("Added 1 to 1 = 2.0" in history[0])
        self.assertTrue("Multiplied 2 with 3 = 6.0" in history[1])

    def test_clear_history(self):
        """Ensure history purge functions correctly."""
        self.calc.add(1, 1)
        self.assertEqual(len(self.calc.get_history()), 1)
        self.calc.clear_history()
        self.assertEqual(len(self.calc.get_history()), 0)

if __name__ == '__main__':
    # Run tests directly if executed as a script
    unittest.main()
