def stamp_tax(kind: str, value: float, manual_fee: float = 0.0) -> float:
    """
    Calculate stamp tax based on transaction type.
    
    Args:
        kind: Type of stamp tax (Asset transfer, Share transfer, Government contract)
        value: Transaction value in KHR
        manual_fee: Manual fee for documents/signage in KHR
    
    Returns:
        Stamp tax amount in KHR
    """
    rates = {
        "Asset transfer": 0.04,
        "Share transfer": 0.001,
        "Government contract": 0.001,
    }
    if kind in rates:
        return value * rates[kind]
    return manual_fee