# Google Fire - YouTube Tutorial Project

A demonstration project showing how to use [Google Fire](https://github.com/google/python-fire) to quickly create command-line interfaces (CLIs) from Python functions, classes, and modules.

This project accompanies a [YouTube tutorial](https://youtu.be/5TXWgVRgDek) on converting Python code into CLIs with zero boilerplate.

If these scripts were useful to you, consider donating to support the Developer Service Blog: https://buy.stripe.com/bIYdTrggi5lZamkdQW

## What is Google Fire?

Google Fire is a Python library that automatically generates CLIs from any Python object using reflection. With minimal code, you can turn functions, classes, and modules into fully functional command-line tools with automatic argument parsing, help text, and error handling.

## Features

- **Zero boilerplate** - No need to write `argparse` code
- **Automatic CLI generation** - Fire reads your function signatures and creates commands
- **Type hints support** - Automatically converts types based on your annotations
- **Built-in help** - Generates help text from docstrings
- **Nested commands** - Classes give you subcommands for free

## Installation

1. Clone this repository:
```bash
git clone https://github.com/nunombispo/GoogleFire-YouTube
cd GoogleFire-YouTube
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

Or install Fire directly:
```bash
pip install fire
```

## Examples

This project includes three examples demonstrating different ways to use Google Fire:

### 1. Simple Function CLI (`calc.py`)

Convert a single function into a CLI:

```bash
python calc.py 2 3
# Output: 5.0

python calc.py --a 2 --b 10
# Output: 12.0

python calc.py --help
```

### 2. Class-Based CLI with Subcommands (`textops.py`)

Each method becomes a command:

```bash
python textops.py upper "hello"
# Output: HELLO

python textops.py repeat "echo" --n 3 --sep=-
# Output: echo-echo-echo

python textops.py --help
python textops.py repeat --help
```

### 3. Multi-Tool CLI (`tools.py`)

Expose multiple tools from one entry point:

```bash
python tools.py greet --name="Ada"
# Output: Hello, Ada!

python tools.py math mul 6 7
# Output: 42

python tools.py math pow 2 8
# Output: 256.0
```

## Project Structure

```
.
├── calc.py          # Simple function-based CLI example
├── textops.py       # Class-based CLI with subcommands
├── tools.py         # Multi-tool CLI using dictionary
├── requirements.txt # Project dependencies
└── README.md        # This file
```

## How It Works

Fire uses Python's reflection capabilities to:

1. **Read function signatures** - Extracts parameter names and types
2. **Generate commands** - Creates CLI commands from function/method names
3. **Parse arguments** - Automatically converts command-line arguments to Python types
4. **Display help** - Generates help text from docstrings and type hints

### Key Concepts

- **Functions** → Single command with arguments
- **Classes** → Namespace with method-based subcommands
- **Dictionaries** → Multi-tool interface with named commands
- **Type hints** → Automatic argument type conversion
- **Docstrings** → Automatic help text generation

## Usage Tips

- Use `--help` at any level to see available commands and options
- Pass arguments positionally or with flags: `python calc.py 2 3` or `python calc.py --a 2 --b 3`
- Boolean flags can be passed as `--flag=True` or `--flag false`
- Lists can be passed as `--items='[1,2,3]'` or space-separated after the command

## Resources

- [Google Fire GitHub Repository](https://github.com/google/python-fire)
- [Google Fire Documentation](https://github.com/google/python-fire/blob/master/docs/guide.md)

## License

This project is provided as-is for educational purposes.

## Contributing

Feel free to submit issues or pull requests with additional examples or improvements!

---

**Happy coding!**

