#!/usr/bin/env python3
"""
Python Calculator Console Application

A simple calculator that evaluates mathematical expressions with support for:
- Basic operations: +, -, *, /
- Parentheses for order of operations
- Error handling for invalid expressions
"""

import re
import sys
from typing import Union


class CalculatorError(Exception):
    """Custom exception for calculator errors"""
    pass


class Calculator:
    """A calculator class that evaluates mathematical expressions"""
    
    def __init__(self):
        # Valid characters for expressions
        self.valid_chars = set('0123456789+-*/.() ')
    
    def validate_expression(self, expression: str) -> str:
        """Validate and clean the input expression"""
        if not expression or not expression.strip():
            raise CalculatorError("Empty expression")
        
        # Remove spaces
        expression = expression.replace(' ', '')
        
        # Check for invalid characters
        invalid_chars = set(expression) - self.valid_chars
        if invalid_chars:
            raise CalculatorError(f"Invalid characters: {', '.join(invalid_chars)}")
        
        # Check for valid number and operator pattern
        if not re.match(r'^[0-9+\-*/.()]+$', expression):
            raise CalculatorError("Invalid expression format")
        
        # Check for consecutive operators
        if re.search(r'[+\-*/]{2,}', expression):
            raise CalculatorError("Consecutive operators not allowed")
        
        # Check for operators at start/end (except minus at start)
        if re.match(r'^[+*/]', expression) or re.search(r'[+\-*/]$', expression):
            raise CalculatorError("Expression cannot start or end with an operator")
        
        # Check for empty parentheses
        if '()' in expression:
            raise CalculatorError("Empty parentheses not allowed")
        
        # Check for balanced parentheses
        if expression.count('(') != expression.count(')'):
            raise CalculatorError("Unbalanced parentheses")
        
        return expression
    
    def evaluate(self, expression: str) -> float:
        """Evaluate a mathematical expression safely"""
        try:
            # Validate the expression first
            clean_expr = self.validate_expression(expression)
            
            # Use eval with restricted globals for safety
            # Only allow basic math operations
            allowed_names = {
                "__builtins__": {},
            }
            
            result = eval(clean_expr, allowed_names)
            
            # Check for division by zero or invalid results
            if not isinstance(result, (int, float)):
                raise CalculatorError("Invalid result type")
            
            if result == float('inf') or result == float('-inf'):
                raise CalculatorError("Result is infinity")
            
            if result != result:  # Check for NaN
                raise CalculatorError("Result is not a number")
            
            return float(result)
            
        except ZeroDivisionError:
            raise CalculatorError("Division by zero")
        except SyntaxError:
            raise CalculatorError("Invalid expression syntax")
        except (ValueError, TypeError) as e:
            raise CalculatorError(f"Calculation error: {str(e)}")
        except Exception as e:
            raise CalculatorError(f"Unexpected error: {str(e)}")


def format_result(result: float) -> str:
    """Format the result for display"""
    # If the result is a whole number, display as integer
    if result.is_integer():
        return str(int(result))
    else:
        # Round to reasonable decimal places
        return f"{result:.10g}"


def main():
    """Main application loop"""
    calculator = Calculator()
    
    print("\n" + "="*50)
    print("    PYTHON CALCULATOR")
    print("="*50)
    print("Supports: +, -, *, /, parentheses")
    print("Examples: (1+2)*3, 10/2+3, (5-2)*(8+1)")
    print("Type 'quit' or 'exit' to close")
    print("="*50 + "\n")
    
    while True:
        try:
            # Get user input
            expression = input("Enter expression: ").strip()
            
            # Check for quit commands
            if expression.lower() in ['quit', 'exit', 'q']:
                print("\nGoodbye!")
                break
            
            # Skip empty input
            if not expression:
                continue
            
            # Calculate result
            result = calculator.evaluate(expression)
            
            # Display result
            print(f"Result: {format_result(result)}\n")
            
        except CalculatorError as e:
            print(f"Error: {e}\n")
        except KeyboardInterrupt:
            print("\n\nGoodbye!")
            break
        except EOFError:
            print("\nGoodbye!")
            break
        except Exception as e:
            print(f"Unexpected error: {e}\n")


if __name__ == "__main__":
    main()