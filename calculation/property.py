def property_tax(assessed_value: float) -> float:
    """Calculate property tax at 0.1% on amount exceeding KHR 100,000,000."""
    threshold = 100_000_000
    taxable_base = max(0.0, assessed_value - threshold)
    return taxable_base * 0.001

def rental_tax(monthly_rent: float, months: int, resident: bool = True) -> float:
    """
    Calculate rental tax based on landlord status.
    
    Args:
        monthly_rent: Monthly rent in KHR
        months: Number of months
        resident: True for residents (10%), False for non-residents (14%)
    
    Returns:
        Total rental tax in KHR
    """
    annual = monthly_rent * months
    rate = 0.10 if resident else 0.14
    return annual * rate