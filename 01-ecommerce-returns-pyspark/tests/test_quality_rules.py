from datetime import date


def valid_order(row):
    """Return True when the required order fields are present and valid."""
    try:
        order_id = row["order_id"].strip()
        customer_id = row["customer_id"].strip()
        amount = float(row["amount"])
        order_date = date.fromisoformat(row["order_date"])

        return bool(
            order_id
            and customer_id
            and amount > 0
            and order_date.isoformat() == row["order_date"]
        )
    except (KeyError, ValueError, TypeError, AttributeError):
        return False


def test_valid_order():
    assert valid_order(
        {
            "order_id": "O1",
            "customer_id": "C1",
            "amount": "12.50",
            "order_date": "2026-01-01",
        }
    )


def test_reject_negative_amount():
    assert not valid_order(
        {
            "order_id": "O1",
            "customer_id": "C1",
            "amount": "-2",
            "order_date": "2026-01-01",
        }
    )


def test_reject_blank_order_id():
    assert not valid_order(
        {
            "order_id": " ",
            "customer_id": "C1",
            "amount": "12",
            "order_date": "2026-01-01",
        }
    )


def test_reject_blank_customer_id():
    assert not valid_order(
        {
            "order_id": "O1",
            "customer_id": " ",
            "amount": "12",
            "order_date": "2026-01-01",
        }
    )


def test_reject_invalid_calendar_date():
    assert not valid_order(
        {
            "order_id": "O1",
            "customer_id": "C1",
            "amount": "12",
            "order_date": "2026-02-30",
        }
    )


def test_reject_non_numeric_amount():
    assert not valid_order(
        {
            "order_id": "O1",
            "customer_id": "C1",
            "amount": "not-a-number",
            "order_date": "2026-01-01",
        }
    )


def test_reject_missing_field():
    assert not valid_order(
        {
            "order_id": "O1",
            "customer_id": "C1",
            "amount": "12",
        }
    )
