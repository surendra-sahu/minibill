from dataclasses import dataclass, field


@dataclass
class Entry:
    customer_id: str
    amount_cents: int  # positive = debit, negative = credit
    memo: str


@dataclass
class Ledger:
    entries: list[Entry] = field(default_factory=list)

    def post(self, customer_id: str, amount_cents: int, memo: str) -> Entry:
        entry = Entry(customer_id, amount_cents, memo)
        self.entries.append(entry)
        return entry

    def balance(self, customer_id: str) -> int:
        return sum(e.amount_cents for e in self.entries
                   if e.customer_id == customer_id)
