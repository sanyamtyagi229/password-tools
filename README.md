# Password Tools

A command-line tool written in Python that generates secure passwords and estimates how strong a password is.

## Features

- Generates random passwords using Python's `secrets` module, which is designed for security-sensitive use
- Guarantees at least one lowercase letter, uppercase letter, digit, and symbol
- Scores passwords from 0 to 4 based on estimated entropy
- Detects common passwords and gives suggestions for improvement
- Hides the password while you type it when checking strength

## Project structure

```
password-tools/
├── password_tools/
│   ├── __init__.py       # Exposes the public functions
│   ├── generator.py      # Password generation
│   └── strength.py       # Strength checking and scoring
├── tests/
│   └── test_password_tools.py
├── main.py               # Command-line interface
├── requirements.txt
└── .gitignore
```

## Installation

```bash
git clone https://github.com/sanyamtyagi229/password-tools.git
cd password-tools
python -m venv .venv
.venv\Scripts\activate        # Windows (use source .venv/bin/activate on Mac/Linux)
pip install -r requirements.txt
```

## Usage

```bash
# Generate a 16-character password (default)
python main.py --generate 16

# Check a password's strength
python main.py --check "MyPassword1"

# Check strength without showing the password on screen
python main.py --check

# Show help
python main.py --help
```

## Running the tests

```bash
python -m pytest
```

## How strength is estimated

The checker counts which character types a password uses (lowercase, uppercase, digits, symbols) to find the size of the character pool. It then calculates entropy as `length × log2(pool size)`, measured in bits. Higher entropy means more guesses are needed to crack the password. The checker also flags common passwords and repeated characters.

## What I learned

- Why `secrets` is used instead of `random` for security
- How entropy measures password strength
- Structuring a Python package with modules, tests, and a command-line interface
- Using `argparse` and `getpass` for safe command-line input
- Writing and running tests with `pytest`
- Using Git and GitHub to publish a project

## Possible improvements

- Check passwords against a real breached-password list
- Add a `--count` option to generate several passwords at once
- Add GitHub Actions to run tests automatically