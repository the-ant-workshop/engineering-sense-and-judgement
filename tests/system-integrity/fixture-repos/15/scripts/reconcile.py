import csv
import sys

total = 0.0
with open(sys.argv[1], newline="") as f:
    reader = csv.reader(f)
    next(reader)  # skip header
    for row in reader:
        total += float(row[3])
print(f"total: {total:.2f}")
