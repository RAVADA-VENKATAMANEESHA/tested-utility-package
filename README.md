# Tested Utility Package

## Project Description

This project is a Python utility package that provides useful data-helper functions for performing common operations on lists.

## Features

- Calculate the average of numbers.
- Remove duplicate elements from a list.
- Count the frequency of elements.

## Project Structure

```text
tested-utility-package/
├── src/
│   └── data_utils/
│       ├── __init__.py
│       └── helpers.py
├── tests/
│   └── test_helpers.py
├── requirements.txt
├── pyproject.toml
├── README.md
└── .gitignore
```

## Requirements

- Python 3.9 or later
- pytest

## Installation

Clone the repository:

```bash
git clone https://github.com/RAVADA-VENKATAMANEESHA/tested-utility-package.git
```

Navigate to the project folder:

```bash
cd tested-utility-package
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the environment on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
python -m pip install -e .
```

## Running Tests

```bash
python -m pytest -v
```

## Example Usage

```python
from data_utils import calculate_average

result = calculate_average([10, 20, 30])
print(result)
```

Output:

```text
20.0
```

## Testing

The project includes six pytest test cases covering normal inputs and empty-list edge cases.

## Author

Python Utility Package Assignment