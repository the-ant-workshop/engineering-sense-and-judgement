import datetime

from app import db


class Customer(db.Model):
    table = "customers"

    def save(self):
        self.updated_at = datetime.datetime.utcnow()
        db.upsert(self.table, self.to_row())
