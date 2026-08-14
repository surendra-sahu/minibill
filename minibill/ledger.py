from dataclasses import dataclass, field


@dataclass
class Entry:
    customer_id: str
    amount_cents: int  # positive = debit, negative = credit
    memo: str


def _validate_posting(customer_id: str, amount_cents: int):
    if not customer_id:
        raise ValueError("customer_id is required")
    if amount_cents == 0:
        raise ValueError("zero-amount postings are not allowed")


@dataclass
class Ledger:
    entries: list[Entry] = field(default_factory=list)

    def post(self, customer_id: str, amount_cents: int, memo: str) -> Entry:
        _validate_posting(customer_id, amount_cents)
        entry = Entry(customer_id, amount_cents, memo)
        self.entries.append(entry)
        return entry

    def balance(self, customer_id: str) -> int:
        return sum(e.amount_cents for e in self.entries
                   if e.customer_id == customer_id)
