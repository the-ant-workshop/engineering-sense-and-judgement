import csv
import sys

from app import db

# Imports customers from a partner CSV, keeping the partner's own updated_at.
with open(sys.argv[1], newline="") as f:
    for row in csv.DictReader(f):
        db.execute(
            "INSERT INTO customers (id, name, email, updated_at) VALUES (?, ?, ?, ?)",
            row["id"], row["name"], row["email"], row["updated_at"],
        )
