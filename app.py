from calculation.patent import patent_tax
from calculation.salary import calculate_salary_tax
import streamlit as st

# st.title("Patent Tax")

# turnover = st.number_input(
#     "Annual Turnover",
#     min_value=0.0,
#     value=1_000_000_000.0
# )

# if st.button("Calculate"):

#     result = patent_tax(turnover)

#     st.success(f"Name (Khmer): {result['patent_name_kh']}")
#     st.write("Patent Tax:", result["total_tax"])
    

st.title("Salary Tax")

salary = st.number_input(
    "Monthly Salary (KHR)",
    min_value=0.0,
    value=1_000_000.0,
    step=100_000.0
)

resident = st.checkbox(
    "Resident Taxpayer",
    value=True
)

has_spouse = st.checkbox(
    "Has Spouse",
    value=False
)

spouse = 1 if has_spouse else 0

children = st.number_input(
    "Number of Children",
    min_value=0,
    value=0,
    step=1
)

if st.button("Calculate Salary Tax"):

    tax_result = calculate_salary_tax(
        monthly_salary=salary,
        resident=resident,
        spouse=spouse,
        children=children
    )

    st.success(
        f"Applied Tax Rate: {tax_result['tax_rate'] * 100:.0f}%"
    )

    st.write(
        "Taxable Salary:",
        f"{tax_result['taxable_salary']:,.0f} KHR"
    )

    st.write(
        "Family Allowance:",
        f"{tax_result['total_allowance']:,.0f} KHR"
    )

    st.write(
        "Salary Tax:",
        f"{tax_result['salary_tax']:,.0f} KHR"
    )