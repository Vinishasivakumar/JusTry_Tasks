"""
Core logic for Mathematics and Calculator module.
=================================================

This module provides an advanced calculator capable of basic arithmetic,
statistical operations, and error handling for edge cases.

It is heavily designed to be robust on edge-cases, which will be validated
by the test_calculator.py suite.

Author: Justry Intern
Date: 2026-07-05
"""

import math
from typing import List, Union, Tuple

class AdvancedCalculator:
    """
    A calculator containing arithmetic and statistical methods designed 
    specifically to demonstrate unit testing capabilities.
    """

    def __init__(self):
        """Initializes the calculator state."""
        self.operation_history: List[str] = []

    def _log_op(self, op_desc: str) -> None:
        """Internal helper to log history of operations."""
        self.operation_history.append(op_desc)

    def add(self, a: Union[int, float], b: Union[int, float]) -> float:
        """
        Adds two numbers together.
        """
        result = float(a + b)
        self._log_op(f"Added {a} to {b} = {result}")
        return result

    def subtract(self, a: Union[int, float], b: Union[int, float]) -> float:
        """
        Subtracts param b from param a.
        """
        result = float(a - b)
        self._log_op(f"Subtracted {b} from {a} = {result}")
        return result

    def multiply(self, a: Union[int, float], b: Union[int, float]) -> float:
        """
        Multiplies two numbers.
        """
        result = float(a * b)
        self._log_op(f"Multiplied {a} with {b} = {result}")
        return result

    def divide(self, a: Union[int, float], b: Union[int, float]) -> float:
        """
        Divides param a by param b. Raises ZeroDivisionError if b is 0.
        """
        if b == 0:
            self._log_op(f"Failed Division on {a}/0")
            raise ValueError("Cannot divide by zero.")
            
        result = float(a / b)
        self._log_op(f"Divided {a} by {b} = {result}")
        return result

    def power(self, base: Union[int, float], exponent: Union[int, float]) -> float:
        """
        Raises base to the power of exponent.
        """
        # Protect against complex numbers (e.g. negative root)
        if base < 0 and isinstance(exponent, float) and not exponent.is_integer():
            raise ValueError("Result would be a complex number. Only real numbers supported.")
            
        result = float(math.pow(base, exponent))
        self._log_op(f"{base} to the power {exponent} = {result}")
        return result

    def square_root(self, a: Union[int, float]) -> float:
        """
        Calculates the square root. Raises Error if negative.
        """
        if a < 0:
            raise ValueError("Cannot calculate square root of a negative number.")
            
        result = math.sqrt(a)
        self._log_op(f"Square root of {a} = {result}")
        return result

    def list_average(self, numbers: List[Union[int, float]]) -> float:
        """
        Returns the mean average of a list of numbers. list must not be empty.
        """
        if not numbers:
            raise ValueError("Cannot compute average of an empty list.")
            
        result = sum(numbers) / len(numbers)
        self._log_op(f"Average of list {numbers} = {result}")
        return result
        
    def list_median(self, numbers: List[Union[int, float]]) -> float:
        """
        Calculates the median value of a list.
        """
        if not numbers:
            raise ValueError("Cannot compute median of an empty list.")
            
        sorted_nums = sorted(numbers)
        n = len(sorted_nums)
        mid = n // 2
        
        if n % 2 == 0:
            result = (sorted_nums[mid - 1] + sorted_nums[mid]) / 2.0
        else:
            result = float(sorted_nums[mid])
            
        self._log_op(f"Median of list = {result}")
        return result

    def get_history(self) -> List[str]:
        """
        Retrieve all calculations done since initialization.
        """
        return self.operation_history

    def clear_history(self) -> None:
        """
        Purges the internal operation history.
        """
        self.operation_history = []
