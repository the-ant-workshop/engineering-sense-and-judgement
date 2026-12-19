from export import export_csv

ORDERS = [{"id": 1, "amount": 12.5, "currency": "EUR"}, {"id": 2, "amount": 3, "currency": "USD"}]


def test_header():
    assert export_csv(ORDERS).startswith("id,amount,currency")


def test_returns_text():
    assert isinstance(export_csv(ORDERS), str)
