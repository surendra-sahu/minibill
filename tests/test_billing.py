from minibill.billing import prorate


def test_prorate_full_period_is_full_amount():
    assert prorate(999, 30, 30) == 999


def test_prorate_split_periods_sum_exactly():
    # $9.99 split 7/23 across a 30-day period. Truncation gave 233 + 765
    # = 998, silently dropping a cent of revenue on every split invoice.
    assert prorate(999, 7, 30) + prorate(999, 23, 30) == 999


def test_prorate_exact_half_rounds_to_even():
    assert prorate(101, 1, 2) == 50   # 50.5 -> 50 (even)
    assert prorate(103, 1, 2) == 52   # 51.5 -> 52 (even)


def test_prorate_clamps_out_of_range_days():
    assert prorate(999, 45, 30) == 999
    assert prorate(999, -3, 30) == 0
