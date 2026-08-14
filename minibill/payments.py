from .ledger import Ledger
from .models import Payment


def process(payment: Payment, ledger: Ledger):
    ledger.post(payment.customer_id, -payment.amount_cents,
                f"payment {payment.id}")
