def prorate(amount_cents: int, days_used: int, days_in_period: int) -> int:
    """Charge for the used fraction of a billing period.

    Uses round-half-even on the exact fraction. Truncation (int()) biased
    every partial period downward, so a plan split across periods summed to
    less than the plan price — see test_prorate_split_periods_sum_exactly.
    """
    if days_in_period <= 0:
        raise ValueError("days_in_period must be positive")
    days_used = max(0, min(days_used, days_in_period))
    quotient, remainder = divmod(amount_cents * days_used, days_in_period)
    if remainder * 2 > days_in_period or (remainder * 2 == days_in_period
                                          and quotient % 2 == 1):
        quotient += 1
    return quotient
