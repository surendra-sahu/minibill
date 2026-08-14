from dataclasses import dataclass
from enum import Enum


class InvoiceStatus(str, Enum):
    OPEN = "open"
    PARTIAL = "partial"
    PAID = "paid"
    VOID = "void"


@dataclass
class Invoice:
    id: str
    customer_id: str
    amount_cents: int
    status: InvoiceStatus = InvoiceStatus.OPEN


@dataclass
class Payment:
    id: str
    customer_id: str
    amount_cents: int
    invoice_id: str | None = None
