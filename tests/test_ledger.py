import pytest

from minibill.ledger import Ledger


def test_post_rejects_invalid_postings():
    led = Ledger()
    with pytest.raises(ValueError):
        led.post("", 100, "no customer")
    with pytest.raises(ValueError):
        led.post("c1", 0, "zero amount")


def test_balance_sums_customer_entries():
    led = Ledger()
    led.post("c1", 1000, "invoice inv-1")
    led.post("c1", -400, "payment pay-1")
    led.post("c2", 250, "invoice inv-2")
    assert led.balance("c1") == 600
    assert led.balance("c2") == 250
