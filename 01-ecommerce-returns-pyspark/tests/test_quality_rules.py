def valid_order(row):
    try:
        return bool(row["order_id"].strip() and row["customer_id"].strip()
                    and float(row["amount"]) > 0 and len(row["order_date"]) == 10)
    except (KeyError, ValueError, AttributeError):
        return False

def test_valid_order():
    assert valid_order({"order_id":"O1","customer_id":"C1","amount":"12","order_date":"2026-01-01"})

def test_reject_negative_amount():
    assert not valid_order({"order_id":"O1","customer_id":"C1","amount":"-2","order_date":"2026-01-01"})
