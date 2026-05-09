# import math


# def progressive_salary_tax(monthly_salary: float) -> float:
#     """
#     Cambodia monthly salary tax for residents.
#     Rates are applied progressively by bracket.
#     """
#     brackets = [
#         (1_500_000, 0.00),
#         (2_000_000, 0.05),
#         (8_500_000, 0.10),
#         (12_500_000, 0.15),
#         (math.inf, 0.20),
#     ]

#     tax = 0.0
#     previous_limit = 0.0

#     for upper, rate in brackets:
#         taxable_slice = max(0.0, min(monthly_salary, upper) - previous_limit)
#         tax += taxable_slice * rate
#         previous_limit = upper
#         if monthly_salary <= upper:
#             break

#     return tax


# def salary_tax_calculator(resident: bool, cash_salary: float, fringe_benefits: float) -> tuple[float, float, float]:
#     """Calculate salary tax components (cash tax, fringe tax, total)."""
#     cash_tax = progressive_salary_tax(cash_salary) if resident else cash_salary * 0.20
#     fringe_tax = fringe_benefits * 0.20 if fringe_benefits > 0 else 0.0
#     total = cash_tax + fringe_tax
#     return cash_tax, fringe_tax, total

from utils.config_loader import load_tax_config

config = load_tax_config()


def calculate_salary_tax(
    monthly_salary: float,
    resident: bool = True,
    spouse: int = 0,
    children: int = 0
) -> dict:
    """
    Calculate Cambodia salary tax.
    """

    salary_config = config["salary_tax"]

    if resident:
        brackets = salary_config["resident_brackets"]
    else:
        brackets = salary_config["non_resident_brackets"]

    family_allowance = salary_config["family_allowance"]

    spouse_allowance = spouse * family_allowance["spouse"]

    child_allowance = children * family_allowance["child"]

    total_allowance = (
        spouse_allowance +
        child_allowance
    )

    taxable_salary = max(
        0,
        monthly_salary - total_allowance
    )

    tax_amount = 0
    applied_rate = 0

    for bracket in brackets:

        min_salary = bracket["min"]
        max_salary = bracket["max"]
        rate = bracket["rate"]
        deduction = bracket["deduction"]

        if max_salary is None:

            if taxable_salary >= min_salary:

                applied_rate = rate

                tax_amount = (
                    taxable_salary * rate
                ) - deduction

                break

        elif min_salary <= taxable_salary <= max_salary:

            applied_rate = rate

            tax_amount = (
                taxable_salary * rate
            ) - deduction

            break

    return {
        "monthly_salary": monthly_salary,
        "taxable_salary": taxable_salary,
        "total_allowance": total_allowance,
        "tax_rate": applied_rate,
        "salary_tax": max(0, tax_amount)
    }


def calculate_fringe_benefit_tax(
    benefit_amount: float
) -> dict:
    """
    Calculate fringe benefit tax separately.
    """

    fringe_rate = config[
        "withholding_tax"
    ]["fringe_benefit_tax"]

    tax_amount = (
        benefit_amount * fringe_rate
    )

    return {
        "benefit_amount": benefit_amount,
        "tax_rate": fringe_rate,
        "fringe_benefit_tax": tax_amount
    }