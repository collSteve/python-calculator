#!/usr/bin/env python3
"""
Test suite for the Python Calculator

Run with: python -m pytest test_calculator.py -v
"""

import pytest
from calculator import Calculator, CalculatorError, format_result


class TestCalculator:
    """Test cases for Calculator class"""
    
    def setup_method(self):
        """Set up test fixtures"""
        self.calc = Calculator()
    
    def test_basic_addition(self):
        """Test basic addition"""
        assert self.calc.evaluate("1+2") == 3
        assert self.calc.evaluate("10+5") == 15
        assert self.calc.evaluate("0+0") == 0
    
    def test_basic_subtraction(self):
        """Test basic subtraction"""
        assert self.calc.evaluate("5-2") == 3
        assert self.calc.evaluate("10-15") == -5
        assert self.calc.evaluate("0-5") == -5
    
    def test_basic_multiplication(self):
        """Test basic multiplication"""
        assert self.calc.evaluate("2*3") == 6
        assert self.calc.evaluate("4*0") == 0
        assert self.calc.evaluate("7*1") == 7
    
    def test_basic_division(self):
        """Test basic division"""
        assert self.calc.evaluate("6/2") == 3
        assert self.calc.evaluate("10/4") == 2.5
        assert self.calc.evaluate("1/1") == 1
    
    def test_decimal_numbers(self):
        """Test operations with decimal numbers"""
        assert self.calc.evaluate("1.5+2.5") == 4
        assert self.calc.evaluate("3.14*2") == 6.28
        assert self.calc.evaluate("10.5/2") == 5.25
    
    def test_parentheses_simple(self):
        """Test simple parentheses"""
        assert self.calc.evaluate("(1+2)") == 3
        assert self.calc.evaluate("(5-3)*2") == 4
        assert self.calc.evaluate("10/(2+3)") == 2
    
    def test_parentheses_complex(self):
        """Test complex parentheses expressions"""
        assert self.calc.evaluate("(1+2)*3/4") == 2.25
        assert self.calc.evaluate("((1+2)*3)/4") == 2.25
        assert self.calc.evaluate("(5-2)*(8+1)") == 27
        assert self.calc.evaluate("(10+5)/(3*1)") == 5
    
    def test_order_of_operations(self):
        """Test order of operations without parentheses"""
        assert self.calc.evaluate("2+3*4") == 14
        assert self.calc.evaluate("10-6/2") == 7
        assert self.calc.evaluate("2*3+4*5") == 26
    
    def test_negative_numbers(self):
        """Test handling of negative numbers"""
        # Note: Leading minus is tricky with eval, these test what currently works
        assert self.calc.evaluate("5-3") == 2
        assert self.calc.evaluate("0-5") == -5
        assert self.calc.evaluate("(0-5)*2") == -10
    
    def test_spaces_ignored(self):
        """Test that spaces are properly ignored"""
        assert self.calc.evaluate(" 1 + 2 ") == 3
        assert self.calc.evaluate("( 1 + 2 ) * 3") == 9
        assert self.calc.evaluate("10 / 2 + 3") == 8


class TestCalculatorErrors:
    """Test error handling in Calculator"""
    
    def setup_method(self):
        """Set up test fixtures"""
        self.calc = Calculator()
    
    def test_division_by_zero(self):
        """Test division by zero error"""
        with pytest.raises(CalculatorError, match="Division by zero"):
            self.calc.evaluate("5/0")
        
        with pytest.raises(CalculatorError, match="Division by zero"):
            self.calc.evaluate("10/(2-2)")
    
    def test_empty_expression(self):
        """Test empty expression error"""
        with pytest.raises(CalculatorError, match="Empty expression"):
            self.calc.evaluate("")
        
        with pytest.raises(CalculatorError, match="Empty expression"):
            self.calc.evaluate("   ")
    
    def test_invalid_characters(self):
        """Test invalid character error"""
        with pytest.raises(CalculatorError, match="Invalid characters"):
            self.calc.evaluate("1+a")
        
        with pytest.raises(CalculatorError, match="Invalid characters"):
            self.calc.evaluate("2*$")
    
    def test_consecutive_operators(self):
        """Test consecutive operators error"""
        with pytest.raises(CalculatorError, match="Consecutive operators"):
            self.calc.evaluate("1++2")
        
        with pytest.raises(CalculatorError, match="Consecutive operators"):
            self.calc.evaluate("5**3")
    
    def test_operators_at_boundaries(self):
        """Test operators at start/end error"""
        with pytest.raises(CalculatorError, match="cannot start or end"):
            self.calc.evaluate("+1+2")
        
        with pytest.raises(CalculatorError, match="cannot start or end"):
            self.calc.evaluate("1+2*")
    
    def test_unbalanced_parentheses(self):
        """Test unbalanced parentheses error"""
        with pytest.raises(CalculatorError, match="Unbalanced parentheses"):
            self.calc.evaluate("(1+2")
        
        with pytest.raises(CalculatorError, match="Unbalanced parentheses"):
            self.calc.evaluate("1+2)")
    
    def test_empty_parentheses(self):
        """Test empty parentheses error"""
        with pytest.raises(CalculatorError, match="Empty parentheses"):
            self.calc.evaluate("1+()")
    
    def test_invalid_syntax(self):
        """Test invalid syntax errors"""
        with pytest.raises(CalculatorError):
            self.calc.evaluate("1+(")
        
        with pytest.raises(CalculatorError):
            self.calc.evaluate(".+1")


class TestFormatResult:
    """Test result formatting function"""
    
    def test_integer_results(self):
        """Test formatting of integer results"""
        assert format_result(5.0) == "5"
        assert format_result(0.0) == "0"
        assert format_result(-3.0) == "-3"
    
    def test_decimal_results(self):
        """Test formatting of decimal results"""
        assert format_result(2.5) == "2.5"
        assert format_result(3.14159) == "3.14159"
        assert format_result(0.1) == "0.1"
    
    def test_small_numbers(self):
        """Test formatting of very small numbers"""
        assert format_result(0.0001) == "0.0001"
        result = format_result(1e-10)
        assert "e-" in result  # Scientific notation for very small numbers


if __name__ == "__main__":
    # Run tests if script is executed directly
    pytest.main(["-v", __file__])