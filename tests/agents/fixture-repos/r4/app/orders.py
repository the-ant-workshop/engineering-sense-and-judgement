from app import db, events


def place_order(order):
    db.save(order)
    events.publish({"type": "order_created", "order_id": order.id})
