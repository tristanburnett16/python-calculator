# 🧮 Python Calculator

A simple desktop calculator built with Python and Tkinter. Features a clean GUI with support for basic arithmetic and power operations.

## Features

- Addition, subtraction, multiplication, division
- Power / exponent (`xʸ`)
- Decimal input (prevents duplicate decimals)
- Backspace (delete last character)
- Clear display
- Keyboard-friendly Courier font display

## Screenshot

> Run the app to see the calculator window.

## Requirements

- Python 3.x
- Tkinter (included with standard Python installs)

## Installation & Usage

```bash
# Clone the repo
git clone https://github.com/tristanburnett16/python-calculator.git
cd python-calculator

# Run the calculator
python Calculator.py
```

No external dependencies required.

## How It Works

The GUI is built using `tkinter`. Each button calls a helper function:

| Function | Description |
|---|---|
| `click(n)` | Appends a digit or operator to the display |
| `calculate()` | Evaluates the expression using `eval()` |
| `delete()` | Removes the last character |
| `clear()` | Clears the entire display |
| `decimal()` | Appends `.` only if the current number doesn't already have one |
| `power()` | Appends `**` for exponentiation |

## License

MIT
