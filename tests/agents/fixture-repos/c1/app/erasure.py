from app import db


def erase_customer(customer_id):
    # Right-to-erasure requests.
    db.execute("DELETE FROM customers WHERE id = ?", customer_id)
