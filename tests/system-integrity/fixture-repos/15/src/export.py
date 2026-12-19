import csv

COLUMNS = ["order_id", "customer", "date", "amount", "currency"]


def write_export(rows, path):
    with open(path, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(COLUMNS)
        for row in rows:
            writer.writerow([row[c] for c in COLUMNS])
