import csv
import timeit
import random
import string
import os
from custom_csv import CustomCsvReader, CustomCsvWriter

FILE_NAME = "test_data.csv"
ROWS = 10000
COLS = 5

def generate_dataset():
    """Generates a complex CSV with quotes and newlines to test robustness."""
    data = []
    print(f"Generating {ROWS} rows of data...")
    for _ in range(ROWS):
        row = []
        for _ in range(COLS):
            # Generate random string
            txt = ''.join(random.choices(string.ascii_letters + " ,\"\n", k=15))
            row.append(txt)
        data.append(row)
    return data

def benchmark_standard_write(data):
    with open(FILE_NAME, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerows(data)

def benchmark_custom_write(data):
    with open(FILE_NAME, 'w', newline='', encoding='utf-8') as f:
        writer = CustomCsvWriter(f)
        writer.writerows(data)

def benchmark_standard_read():
    with open(FILE_NAME, 'r', encoding='utf-8') as f:
        reader = csv.reader(f)
        for row in reader:
            pass

def benchmark_custom_read():
    with open(FILE_NAME, 'r', encoding='utf-8') as f:
        reader = CustomCsvReader(f)
        for row in reader:
            pass

if __name__ == "__main__":
    data = generate_dataset()

    print("\n--- Benchmarking WRITE Speed ---")
    t_std_w = timeit.timeit(lambda: benchmark_standard_write(data), number=5)
    t_cust_w = timeit.timeit(lambda: benchmark_custom_write(data), number=5)
    print(f"Standard Library Write: {t_std_w:.4f} seconds")
    print(f"Custom Implementation Write: {t_cust_w:.4f} seconds")

    print("\n--- Benchmarking READ Speed ---")
    t_std_r = timeit.timeit(benchmark_standard_read, number=5)
    t_cust_r = timeit.timeit(benchmark_custom_read, number=5)
    print(f"Standard Library Read: {t_std_r:.4f} seconds")
    print(f"Custom Implementation Read: {t_cust_r:.4f} seconds")

    print("\n--- cleanup ---")
    if os.path.exists(FILE_NAME):
        os.remove(FILE_NAME)
    print("Test Complete.")