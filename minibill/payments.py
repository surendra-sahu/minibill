import logging

from .ledger import Ledger
from .models import Payment

log = logging.getLogger(__name__)


def capture_payment(payment: Payment, ledger: Ledger):
    """Capture a payment onto the ledger."""
    log.info("capturing payment %s for %s", payment.id, payment.customer_id)
    ledger.post(payment.customer_id, -payment.amount_cents,
                f"payment {payment.id}")
