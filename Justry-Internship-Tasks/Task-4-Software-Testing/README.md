# Task 4: Software Testing Validation

## Objective
To develop a robust class logic module and assert its absolute stability via comprehensive unit tests using Python's native `unittest` framework.

## Overview
This task consists of two python files:
- **`calculator.py`**: A complex calculator capable of general arithmetic and statistical computations. It includes intentional safety gates throwing `ValueErrors` for undefined or imaginary results (like dividing by zero or taking the square root of a negative).
- **`test_calculator.py`**: 17 complete unit tests ensuring complete code coverage. This suite runs setup functions to isolate tests, prevents regression bugs, asserts accurate mathematical handling, and checks state history logic.

## Execution and Validation

The project relies entirely on the Python Core language.

1. **Run the Test Suite Automatically**
   Execute the test script directly. The unittest module will automatically discover and run all `test_` methods.
   ```bash
   python test_calculator.py -v
   ```
   *Note: Using the `-v` (verbose) flag displays a detailed breakdown of each test parsed.*

2. **Expected Output**
   You should expect all 17 tests to pass gracefully without errors:
   ```text
   Ran 17 tests in 0.003s
   OK
   ```
