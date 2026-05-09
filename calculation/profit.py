def profit_tax(taxable_profit: float, rate_percent: float = 20.0) -> float:
    """Calculate profit tax at specified rate."""
    return taxable_profit * (rate_percent / 100.0)


def advanced_tax(income: float, rate_percent: float = 1.0) -> float:
    """
    Advanced tax for business with configurable rate.
    Used as simplified tax regime for small businesses.
    """
    return income * (rate_percent / 100.0)