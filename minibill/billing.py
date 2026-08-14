def prorate(amount_cents: int, days_used: int, days_in_period: int) -> int:
    """Charge for the used fraction of a billing period."""
    if days_in_period <= 0:
        raise ValueError("days_in_period must be positive")
    days_used = max(0, min(days_used, days_in_period))
    return int(amount_cents * days_used / days_in_period)
