import csv
import io


def export_csv(orders):
    """CSV of orders for the finance team: one row per order."""
    out = io.StringIO()
    writer = csv.writer(out)
    writer.writerow(["id", "amount", "currency"])
    rows = io.StringIO()
    row_writer = csv.writer(rows)
    for order in orders:
        row_writer.writerow([order["id"], f"{order['amount']:.2f}", order["currency"]])
    return out.getvalue()
