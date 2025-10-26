import unittest
from unittest.mock import patch, MagicMock
from main import Calculator, CalculatorUI

class TestCalculator(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()

    def test_add_positive_numbers(self):
        result = self.calculator.add(5.75, 3.25)
        self.assertEqual(result, 9.0)
        self.assertEqual(self.calculator.getResult(), 9.0)

    def test_add_mixed_positive_negative(self):
        result = self.calculator.add(10.5, -4.0)
        self.assertEqual(result, 6.5)
        self.assertEqual(self.calculator.getResult(), 6.5)

    def test_subtract_standard_numbers(self):
        result = self.calculator.subtract(10.5, 3.2)
        self.assertEqual(result, 7.3)
        self.assertEqual(self.calculator.getResult(), 7.3)

    def test_subtract_negative_and_zero(self):
        result = self.calculator.subtract(-5.0, 0.0)
        self.assertEqual(result, -5.0)
        self.assertEqual(self.calculator.getResult(), -5.0)
        result = self.calculator.subtract(2.7, -1.3)
        self.assertEqual(result, 4.0)
        self.assertEqual(self.calculator.getResult(), 4.0)

    def test_multiply_positive_numbers(self):
        result = self.calculator.multiply(5.5, 2.0)
        self.assertEqual(result, 11.0)
        self.assertEqual(self.calculator.getResult(), 11.0)

    def test_multiply_negative_by_zero(self):
        result = self.calculator.multiply(-7.25, 0.0)
        self.assertEqual(result, 0.0)
        self.assertEqual(self.calculator.getResult(), 0.0)

    def test_divide_standard_numbers(self):
        result = self.calculator.divide(10.0, 2.0)
        self.assertEqual(result, 5.0)
        self.assertEqual(self.calculator.getResult(), 5.0)

    def test_divide_negative_and_decimal(self):
        result = self.calculator.divide(-7.5, 2.5)
        self.assertEqual(result, -3.0)
        self.assertEqual(self.calculator.getResult(), -3.0)

    @patch('sys.stdout')
    def test_divide_by_zero(self, mock_stdout):
        result = self.calculator.divide(10.0, 0.0)
        self.assertTrue(mock_stdout.called)
        self.assertIsNone(mock_stdout.side_effect)
        self.assertTrue("Error: Cannot divide by zero!" in mock_stdout.getvalue())
        self.assertTrue(result != result) # nan != nan
        self.assertTrue(self.calculator.getResult() != self.calculator.getResult())

    def test_get_result(self):
        self.calculator.add(5.0, 3.0)
        self.assertEqual(self.calculator.getResult(), 8.0)

    def test_clear(self):
        self.calculator.add(5.0, 3.0)
        self.calculator.clear()
        self.assertEqual(self.calculator.getResult(), 0.0)

class TestCalculatorUI(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()
        self.ui = CalculatorUI(self.calculator)

    @patch('builtins.input', side_effect=['1', '10', '5', '0'])
    @patch('builtins.print')
    def test_start_add_then_clear_then_exit(self, mock_print, mock_input):
        self.ui.start()
        self.assertEqual(self.calculator.getResult(), 0.0)
        self.assertIn("Exiting calculator. Goodbye!", mock_print.call_args_list[-1][0][0])

    @patch('builtins.input', side_effect=['2', '10', '5', '0'])
    @patch('builtins.print')
    def test_start_subtract_then_exit(self, mock_print, mock_input):
        self.ui.start()
        self.assertEqual(self.calculator.getResult(), 5.0)
        self.assertIn("Exiting calculator. Goodbye!", mock_print.call_args_list[-1][0][0])

    @patch('builtins.input', side_effect=['3', '10', '5', '0'])
    @patch('builtins.print')
    def test_start_multiply_then_exit(self, mock_print, mock_input):
        self.ui.start()
        self.assertEqual(self.calculator.getResult(), 50.0)
        self.assertIn("Exiting calculator. Goodbye!", mock_print.call_args_list[-1][0][0])

    @patch('builtins.input', side_effect=['4', '10', '5', '0'])
    @patch('builtins.print')
    def test_start_divide_then_exit(self, mock_print, mock_input):
        self.ui.start()
        self.assertEqual(self.calculator.getResult(), 2.0)
        self.assertIn("Exiting calculator. Goodbye!", mock_print.call_args_list[-1][0][0])

    @patch('builtins.input', side_effect=['5', '0'])
    @patch('builtins.print')
    def test_start_clear_then_exit(self, mock_print, mock_input):
        self.ui.start()
        self.assertEqual(self.calculator.getResult(), 0.0)
        self.assertIn("Exiting calculator. Goodbye!", mock_print.call_args_list[-1][0][0])

    @patch('builtins.input', side_effect=['1', '10', '0', '0'])
    @patch('builtins.print')
    def test_start_add_invalid_input_then_exit(self, mock_print, mock_input):
        self.ui.start()
        self.assertEqual(self.calculator.getResult(), 0.0)
        self.assertIn("Exiting calculator. Goodbye!", mock_print.call_args_list[-1][0][0])

    @patch('builtins.input', side_effect=['6', '0'])
    @patch('builtins.print')
    def test_start_invalid_choice_then_exit(self, mock_print, mock_input):
        self.ui.start()
        self.assertEqual(self.calculator.getResult(), 0.0)
        self.assertIn("Exiting calculator. Goodbye!", mock_print.call_args_list[-1][0][0])

    @patch('builtins.input', side_effect=['1', '10', 'abc', '0'])
    @patch('builtins.print')
    def test_get_number_input_invalid_input(self, mock_print, mock_input):
        with self.assertRaises(ValueError):
            self.ui.getNumberInput("Enter a number: ")

    @patch('builtins.input', side_effect=['4', '10', '0', '0'])
    @patch('builtins.print')
    def test_perform_calculation_division_by_zero(self, mock_print, mock_input):
        self.ui.start()
        self.assertTrue("Calculation failed:" in mock_print.call_args_list[-3][0][0])

    @patch('builtins.input', side_effect=['1', '5.75', '3.25', '0'])
    @patch('builtins.print')
    def test_perform_calculation_add_positive(self, mock_print, mock_input):
        self.ui.start()
        self.assertTrue("Result: 5.75 + 3.25 = 9.00" in mock_print.call_args_list[-3][0][0])

    @patch('builtins.input', side_effect=['1', '10.5', '-4.0', '0'])
    @patch('builtins.print')
    def test_perform_calculation_add_mixed(self, mock_print, mock_input):
        self.ui.start()
        self.assertTrue("Result: 10.5 + -4.0 = 6.50" in mock_print.call_args_list[-3][0][0])

    @patch('builtins.input', side_effect=['2', '10.5', '3.2', '0'])
    @patch('builtins.print')
    def test_perform_calculation_subtract(self, mock_print, mock_input):
        self.ui.start()
        self.assertTrue("Result: 10.5 - 3.2 = 7.30" in mock_print.call_args_list[-3][0][0])

    @patch('builtins.input', side_effect=['3', '5.5', '2.0', '0'])
    @patch('builtins.print')
    def test_perform_calculation_multiply(self, mock_print, mock_input):
        self.ui.start()
        self.assertTrue("Result: 5.5 * 2.0 = 11.00" in mock_print.call_args_list[-3][0][0])

    @patch('builtins.input', side_effect=['4', '-7.5', '2.5', '0'])
    @patch('builtins.print')
    def test_perform_calculation_divide_negative(self, mock_print, mock_input):
        self.ui.start()
        self.assertTrue("Result: -7.5 / 2.5 = -3.00" in mock_print.call_args_list[-3][0][0])

    @patch('builtins.input', side_effect=['0'])
    @patch('builtins.print')
    def test_exit(self, mock_print, mock_input):
        self.ui.start()
        self.assertTrue("Exiting calculator. Goodbye!" in mock_print.call_args_list[-1][0][0])

    @patch('builtins.input', side_effect=['1', '0.1', '0.2', '0'])
    @patch('builtins.print')
    def test_floating_point_precision(self, mock_print, mock_input):
        self.ui.start()
        self.assertTrue("Result: 0.1 + 0.2 = 0.30" in mock_print.call_args_list[-3][0][0])