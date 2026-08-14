"""Match incoming payments to open invoices.

Matching passes, in order of confidence:
1. Explicit: payment carries an invoice_id.
2. Exact: unique open invoice for the customer with the same amount.
3. Accumulating: payments applied oldest-invoice-first, allowing partial
   payment; overpayment becomes a customer credit.
"""
from dataclasses import dataclass, field

from .models import Invoice, InvoiceStatus, Payment


@dataclass
class Match:
    payment_id: str
    invoice_id: str
    applied_cents: int
    rule: str  # "explicit" | "exact" | "accumulated"


@dataclass
class Report:
    matches: list[Match] = field(default_factory=list)
    credits: dict[str, int] = field(default_factory=dict)   # customer -> cents
    unmatched: list[str] = field(default_factory=list)      # payment ids


def _apply(inv: Invoice, remaining: dict[str, int], amount: int) -> int:
    """Apply up to `amount` cents to an invoice; return cents consumed."""
    due = remaining[inv.id]
    applied = min(due, amount)
    remaining[inv.id] = due - applied
    if remaining[inv.id] == 0:
        inv.status = InvoiceStatus.PAID
    elif applied > 0:
        inv.status = InvoiceStatus.PARTIAL
    return applied


def reconcile(invoices: list[Invoice], payments: list[Payment]) -> Report:
    report = Report()
    open_invs = [i for i in invoices if i.status in
                 (InvoiceStatus.OPEN, InvoiceStatus.PARTIAL)]
    remaining = {i.id: i.amount_cents for i in open_invs}
    by_id = {i.id: i for i in open_invs}

    for pay in payments:
        amount = pay.amount_cents

        # Pass 1: explicit invoice reference.
        if pay.invoice_id and pay.invoice_id in by_id:
            applied = _apply(by_id[pay.invoice_id], remaining, amount)
            report.matches.append(Match(pay.id, pay.invoice_id, applied, "explicit"))
            amount -= applied

        # Pass 2: unique exact-amount open invoice for this customer.
        elif amount > 0:
            candidates = [i for i in open_invs
                          if i.customer_id == pay.customer_id
                          and remaining[i.id] == amount]
            if len(candidates) == 1:
                inv = candidates[0]
                applied = _apply(inv, remaining, amount)
                report.matches.append(Match(pay.id, inv.id, applied, "exact"))
                amount -= applied

        # Pass 3: accumulate oldest-first across the customer's open invoices.
        if amount > 0:
            for inv in open_invs:
                if inv.customer_id != pay.customer_id or remaining[inv.id] == 0:
                    continue
                applied = _apply(inv, remaining, amount)
                if applied:
                    report.matches.append(
                        Match(pay.id, inv.id, applied, "accumulated"))
                amount -= applied
                if amount == 0:
                    break

        # Leftover money is a credit; a payment that touched nothing is unmatched.
        if amount == pay.amount_cents:
            report.unmatched.append(pay.id)
        elif amount > 0:
            report.credits[pay.customer_id] = (
                report.credits.get(pay.customer_id, 0) + amount)

    return report
