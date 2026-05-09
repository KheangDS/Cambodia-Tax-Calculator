def vat(amount: float, rate_percent: float = 10.0) -> float:
    """Calculate Value Added Tax (VAT) at specified rate."""
    return amount * (rate_percent / 100.0)