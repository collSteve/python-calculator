# Python Calculator

A simple console-based calculator application that evaluates mathematical expressions with support for basic operations and parentheses.

## Features

✅ **Basic Operations**: Addition (+), Subtraction (-), Multiplication (*), Division (/)
✅ **Parentheses Support**: Full support for parentheses to control order of operations
✅ **Expression Parsing**: Handles complex expressions like `(1+2)*3/4`
✅ **Error Handling**: Comprehensive error handling for invalid expressions
✅ **User-Friendly Interface**: Clean console interface with continue/quit options
✅ **Input Validation**: Validates expressions before evaluation
✅ **Decimal Support**: Works with both integers and decimal numbers

## Installation

1. Clone this repository:
```bash
git clone https://github.com/collSteve/python-calculator.git
cd python-calculator
```

2. (Optional) Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies (for testing):
```bash
pip install -r requirements.txt
```

## Usage

Run the calculator:
```bash
python calculator.py
```

### Example Session
```
==================================================
    PYTHON CALCULATOR
==================================================
Supports: +, -, *, /, parentheses
Examples: (1+2)*3, 10/2+3, (5-2)*(8+1)
Type 'quit' or 'exit' to close
==================================================

Enter expression: 2+3*4
Result: 14

Enter expression: (1+2)*3/4
Result: 2.25

Enter expression: (5-2)*(8+1)
Result: 27

Enter expression: quit
Goodbye!
```

### Supported Expressions

- **Basic arithmetic**: `2+3`, `10-5`, `4*6`, `15/3`
- **Decimal numbers**: `3.14*2`, `10.5/2`
- **Parentheses**: `(1+2)*3`, `10/(2+3)`
- **Complex expressions**: `(5-2)*(8+1)`, `((1+2)*3)/4`
- **Order of operations**: `2+3*4` (equals 14, not 20)

### Commands

- Enter any mathematical expression to calculate
- Type `quit`, `exit`, or `q` to close the application
- Press `Ctrl+C` to exit at any time

## Error Handling

The calculator handles various error conditions:

- **Division by zero**: `5/0`
- **Invalid characters**: `2+a`, `3*$`
- **Empty expressions**: ` ` (spaces only)
- **Unbalanced parentheses**: `(1+2`, `1+2)`
- **Consecutive operators**: `1++2`, `5**3`
- **Invalid syntax**: expressions that don't make mathematical sense

## Testing

Run the test suite:
```bash
# Run all tests
python -m pytest test_calculator.py -v

# Run with coverage (if installed)
python -m pytest test_calculator.py --cov=calculator -v
```

### Test Coverage

The test suite includes:
- Basic arithmetic operations
- Parentheses and order of operations
- Decimal number handling
- Comprehensive error condition testing
- Input validation testing
- Result formatting testing

## Code Structure

```
python-calculator/
├── calculator.py       # Main calculator application
├── test_calculator.py  # Comprehensive test suite
├── requirements.txt    # Python dependencies
└── README.md          # This file
```

### Key Components

- **`Calculator` class**: Core calculation engine with validation
- **`CalculatorError` class**: Custom exception for calculator-specific errors
- **`format_result()` function**: Formats results for clean display
- **`main()` function**: Interactive console interface

## Technical Details

- **Python Version**: Compatible with Python 3.6+
- **Expression Evaluation**: Uses Python's built-in `eval()` with restricted scope for safety
- **Input Validation**: Multi-layer validation before expression evaluation
- **Error Handling**: Comprehensive error catching and user-friendly messages

## Security Considerations

This calculator uses Python's `eval()` function but with important safety measures:
- Input validation restricts allowed characters
- `eval()` is called with restricted globals (`__builtins__: {}`)
- Only mathematical expressions with numbers and basic operators are allowed
- No variable names or function calls are permitted

## Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/new-feature`
3. Make your changes and add tests
4. Run the test suite: `python -m pytest test_calculator.py -v`
5. Commit your changes: `git commit -m 'Add new feature'`
6. Push to the branch: `git push origin feature/new-feature`
7. Submit a pull request

## License

This project is open source and available under the [MIT License](LICENSE).