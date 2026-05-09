# def patent_tax(category: str, turnover: float, extra_branches: int = 0) -> float:
#     """
#     Calculate patent tax based on business category and optional branches.
    
#     Args:
#         category: "Small", "Medium", or "Large"
#         turnover: Annual turnover in KHR
#         extra_branches: Number of additional branches
    
#     Returns:
#         Annual patent tax in KHR
#     """
#     if category == "Small":
#         base = 400_000
#     elif category == "Medium":
#         base = 1_200_000
#     else:
#         base = 5_000_000 if turnover > 10_000_000_000 else 3_000_000

#     if category == "Large" and extra_branches > 0:
#         base += 3_000_000 * extra_branches

#     return base

from utils.config_loader import load_tax_config

config = load_tax_config()

def classify_taxpayer(turnover: float) -> str:
    """
    Automatically classify taxpayer type
    based on annual turnover.
    """

    taxpayer_types = config["taxpayer_type"]

    for taxpayer in taxpayer_types:

        min_turnover = taxpayer["annual_turnover"]["min"]
        max_turnover = taxpayer["annual_turnover"]["max"]

        if max_turnover is None:

            if turnover >= min_turnover:
                return taxpayer

        elif min_turnover <= turnover <= max_turnover:
            return taxpayer

    raise ValueError("Unable to classify taxpayer")

def patent_tax(turnover: float) -> dict:
    """
    Calculate annual patent tax.
    """
    
    taxpayer = classify_taxpayer(turnover)

    print("Taxpayer:", taxpayer)

    category_code = taxpayer["code"]

    print("Category Code:", category_code)

    patent_rates = config["patent_rate"]

    print("Patent Rates:", patent_rates)

    patent_name_kh = taxpayer["name_kh"]

    base_tax = patent_rates[category_code]

    return {
        "category_code": category_code,
        "patent_name_kh": patent_name_kh,
        "total_tax": base_tax,
    }
    
if __name__ == "__main__":

    result = patent_tax(
        turnover=12_000_000_000,
        extra_branches=2
    )

    print(result)