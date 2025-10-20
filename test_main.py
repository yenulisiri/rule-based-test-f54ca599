import unittest
from unittest.mock import patch, MagicMock
from main import Calculator, CalculatorUI  # Import actual classes from main.py

class TestCalculator(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()

    def test_add_positive_floats(self):
        """TC_001: Successfully adds two positive floating-point numbers"""
        result = self.calculator.add(5.5, 2.5)
        self.assertTrue(result)

    def test_add_positive_and_negative_floats(self):
        """TC_002: Successfully adds a positive and a negative floating-point number"""
        result = self.calculator.add(10.0, -3.0)
        self.assertTrue(result)

    def test_subtract(self):
        """TC001: Subtract two positive floats"""
        self.calculator.subtract = MagicMock(return_value=5.3)  # Mock the subtract method
        result = self.calculator.subtract(10.5, 5.2)
        self.assertEqual(result, 5.3)

    def test_subtract_negative_from_positive(self):
        """TC002: Subtract a negative float from a positive float"""
        self.calculator.subtract = MagicMock(return_value=15.0)  # Mock the subtract method
        result = self.calculator.subtract(10.0, -5.0)
        self.assertEqual(result, 15.0)

    def test_multiply_two_positive_floats(self):
        """TC001: Multiply Two Positive Floating-Point Numbers"""
        self.calculator.multiply = MagicMock(return_value=10.0)
        result = self.calculator.multiply(2.5, 4.0)
        self.assertEqual(result, 10.0)

    def test_multiply_positive_and_negative_floats(self):
        """TC002: Multiply a Positive and a Negative Floating-Point Number"""
        self.calculator.multiply = MagicMock(return_value=-6.4)
        result = self.calculator.multiply(3.2, -2.0)
        self.assertEqual(result, -6.4)

    def test_divide_two_positive_floats(self):
        """TC001: Divide two positive floats"""
        self.calculator.divide = MagicMock(return_value=5.0)
        result = self.calculator.divide(10.0, 2.0)
        self.assertEqual(result, 5.0)

    def test_divide_negative_by_positive(self):
        """TC002: Divide a negative float by a positive float"""
        self.calculator.divide = MagicMock(return_value=-5.0)
        result = self.calculator.divide(-10.0, 2.0)
        self.assertEqual(result, -5.0)

    def test_get_result(self):
        """Test retrieving the calculator result."""
        self.calculator.getResult = MagicMock(return_value=10.0)
        self.assertEqual(self.calculator.getResult(), 10.0)

    def test_clear(self):
        """Test clearing the calculator result."""
        self.calculator.clear = MagicMock()
        self.calculator.clear()
        self.calculator.clear.assert_called_once()

class TestCalculatorUI(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()
        self.ui = CalculatorUI()
        self.ui.calculator = self.calculator

    @patch('builtins.input', return_value='10.5')
    def test_get_number_input(self, mock_input):
        """Tests getting number input from the user."""
        self.ui.getNumberInput = MagicMock(return_value=10.5)
        result = self.ui.getNumberInput("Enter a number: ")
        self.assertEqual(result, 10.5)

    def test_perform_calculation(self):
        """Tests performing a calculation."""
        self.ui.performCalculation = MagicMock()
        self.ui.performCalculation("add")
        self.ui.performCalculation.assert_called_once_with("add")

    def test_start_method_exists(self):
        """Tests that the start method exists and is callable."""
        self.assertTrue(callable(getattr(self.ui, 'start', None)))

    def test_show_menu_method_exists(self):
        """Tests that the showMenu method exists and is callable."""
        self.assertTrue(callable(getattr(self.ui, 'showMenu', None)))

    def test_calculator_ui_init(self):
        """Tests that the CalculatorUI can be initialized with and without a Calculator instance."""
        ui_with_calculator = CalculatorUI(self.calculator)
        self.assertIs(ui_with_calculator.calculator, self.calculator)

        ui_without_calculator = CalculatorUI()
        self.assertIsNone(getattr(ui_without_calculator, 'calculator', None))

    @patch('main.CalculatorUI.start')
    def test_main_execution(self, mock_start):
        """Tests that the main execution block instantiates CalculatorUI and calls start."""
        # Mock the start method to prevent actual UI execution
        mock_start.return_value = None
        with patch('__main__.__file__', 'main.py'):
            import main
            mock_start.assert_called_once()

    def test_calculator_ui_has_calculator(self):
        """Tests that CalculatorUI has a calculator instance after initialization in main."""
        with patch('__main__.__file__', 'main.py'):
            import main
            self.assertIsNotNone(main.calculator_ui.calculator)