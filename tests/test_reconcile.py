from minibill.models import Invoice, InvoiceStatus, Payment
from minibill.reconcile import reconcile


def test_explicit_reference_wins_over_amount():
    invs = [Invoice("inv-1", "c1", 500), Invoice("inv-2", "c1", 500)]
    rep = reconcile(invs, [Payment("p1", "c1", 500, invoice_id="inv-2")])
    assert rep.matches[0].invoice_id == "inv-2"
    assert rep.matches[0].rule == "explicit"
    assert invs[1].status == InvoiceStatus.PAID


def test_exact_match_requires_uniqueness():
    invs = [Invoice("inv-1", "c1", 500), Invoice("inv-2", "c1", 500)]
    rep = reconcile(invs, [Payment("p1", "c1", 500)])
    # Ambiguous exact amount falls through to oldest-first accumulation.
    assert rep.matches[0].invoice_id == "inv-1"
    assert rep.matches[0].rule == "accumulated"


def test_partial_payment_marks_invoice_partial():
    invs = [Invoice("inv-1", "c1", 1000)]
    rep = reconcile(invs, [Payment("p1", "c1", 400)])
    assert invs[0].status == InvoiceStatus.PARTIAL
    assert rep.matches[0].applied_cents == 400


def test_overpayment_becomes_credit():
    invs = [Invoice("inv-1", "c1", 300)]
    rep = reconcile(invs, [Payment("p1", "c1", 500)])
    assert rep.credits == {"c1": 200}
    assert invs[0].status == InvoiceStatus.PAID


def test_one_payment_spans_multiple_invoices():
    invs = [Invoice("inv-1", "c1", 300), Invoice("inv-2", "c1", 200)]
    rep = reconcile(invs, [Payment("p1", "c1", 450)])
    assert [m.applied_cents for m in rep.matches] == [300, 150]
    assert invs[0].status == InvoiceStatus.PAID
    assert invs[1].status == InvoiceStatus.PARTIAL


def test_foreign_customer_payment_is_unmatched():
    invs = [Invoice("inv-1", "c1", 300)]
    rep = reconcile(invs, [Payment("p1", "c9", 300)])
    assert rep.unmatched == ["p1"]
