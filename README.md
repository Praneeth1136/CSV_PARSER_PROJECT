# Custom CSV Parser

## Overview
This project is a custom implementation of a CSV Reader and Writer in Python, built from scratch without using the `csv` library. It demonstrates handling of complex CSV edge cases such as:
- Fields containing commas `,`
- Fields containing double quotes `"`
- Fields containing newlines `\n` (embedded newlines)

## Installation & Setup
No external libraries are required. This project uses only Python standard libraries (`io`, `random`, `string`, `timeit`).

1. Clone or download the repository.
2. Ensure you have Python 3.x installed.

## Usage

### Using the Reader
```python
from custom_csv import CustomCsvReader

with open('data.csv', 'r') as f:
    reader = CustomCsvReader(f)
    for row in reader:
        print(row)  # Returns a list of strings
```

### Using the Writer
```python
from custom_csv import CustomCsvWriter

data = [["Name", "Age"], ["Alice", 25], ["Bob", 30]]

with open('output.csv', 'w') as f:
    writer = CustomCsvWriter(f)
    writer.writerows(data)
```

## Benchmark Analysis
A performance test was conducted comparing this custom implementation against Python's standard `csv` module using a dataset of 10,000 rows.

### Results
- **Standard Library Write Time:** 0.0609 s
- **Custom Implementation Write Time:** 0.0748 s
- **Standard Library Read Time:** 0.0808 s
- **Custom Implementation Read Time:** 0.5055 s

### Analysis
The custom implementation is slower than the standard library. This is expected because:
1. **C vs Python:** The standard `csv` module is implemented in C, which is highly optimized for performance. The custom implementation is pure Python.
2. **String Manipulation:** The custom parser processes characters one by one using Python loops, which adds interpretation overhead compared to C-level buffering.
