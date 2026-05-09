def vehicle_tax_ev(hp_band: str, age_band: str) -> int:
    """
    Calculate electric vehicle tax based on horsepower and age bands.
    
    Args:
        hp_band: Horsepower band ("Up to 150 hp", "150-200 hp", etc.)
        age_band: Age band ("First 5 years", "6-10 years", "11+ years")
    
    Returns:
        Annual vehicle tax in KHR
    """
    table = {
        "Up to 150 hp": {"First 5 years": 100_000, "6-10 years": 80_000, "11+ years": 60_000},
        "150-200 hp": {"First 5 years": 150_000, "6-10 years": 100_000, "11+ years": 80_000},
        "200-250 hp": {"First 5 years": 300_000, "6-10 years": 150_000, "11+ years": 100_000},
        "250-300 hp": {"First 5 years": 500_000, "6-10 years": 250_000, "11+ years": 150_000},
        "Over 300 hp": {"First 5 years": 800_000, "6-10 years": 400_000, "11+ years": 200_000},
    }
    return table[hp_band][age_band]

