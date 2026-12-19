from app import db, reporting


def run():
    rows = db.query("SELECT * FROM customers")
    with reporting.transaction() as tx:
        tx.execute("DELETE FROM customers")
        tx.insert_many("customers", rows)
