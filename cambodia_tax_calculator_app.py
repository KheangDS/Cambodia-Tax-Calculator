import base64
import html
import math
from pathlib import Path
import streamlit as st


# ---------------------------
# Page setup
# ---------------------------
APP_TITLE_KM = "កម្មវិធីគណនាពន្ធកម្ពុជា"
APP_TITLE_EN = "Cambodia Tax Calculator"
LOGO_PATH = Path("image.png")

# Language support
LANGUAGE_KEY = "app_language"

st.set_page_config(
    page_title=APP_TITLE_EN,
    page_icon=str(LOGO_PATH) if LOGO_PATH.exists() else "KH",
    layout="wide",
    initial_sidebar_state="collapsed",
)


# ---------------------------
# Constants
# ---------------------------
# Constants (Language-Aware Display Function)
# ---------------------------
def get_display_value(lang, kh_value, en_value):
    """Helper function to return language-appropriate value"""
    return kh_value if lang == "kh" else en_value


def get_tax_group_title(group, lang):
    """Get language-appropriate tax group title"""
    return group["kh_title"] if lang == "kh" else group["en_title"]


def get_tax_group_body(group, lang):
    """Get language-appropriate tax group body"""
    return group["kh_body"] if lang == "kh" else group["en_body"]



def format_business_category(key):
    """Format business category for display"""
    lang = st.session_state.get(LANGUAGE_KEY, "kh")
    if key in BUSINESS_CATEGORIES:
        value_dict = BUSINESS_CATEGORIES[key]
        if isinstance(value_dict, dict):
            return value_dict.get(lang, value_dict.get("en", key))
    return key


def format_stamp_type(key):
    """Format stamp type for display"""
    lang = st.session_state.get(LANGUAGE_KEY, "kh")
    if key in STAMP_TYPES:
        value_dict = STAMP_TYPES[key]
        if isinstance(value_dict, dict):
            return value_dict.get(lang, value_dict.get("en", key))
    return key


def format_vehicle_mode(key):
    """Format vehicle mode for display"""
    lang = st.session_state.get(LANGUAGE_KEY, "kh")
    if key in VEHICLE_MODES:
        value_dict = VEHICLE_MODES[key]
        if isinstance(value_dict, dict):
            return value_dict.get(lang, value_dict.get("en", key))
    return key


def format_hp_band(key):
    """Format horsepower band for display"""
    lang = st.session_state.get(LANGUAGE_KEY, "kh")
    if key in HP_BANDS:
        value_dict = HP_BANDS[key]
        if isinstance(value_dict, dict):
            return value_dict.get(lang, value_dict.get("en", key))
    return key


def format_age_band(key):
    """Format age band for display"""
    lang = st.session_state.get(LANGUAGE_KEY, "kh")
    if key in AGE_BANDS:
        value_dict = AGE_BANDS[key]
        if isinstance(value_dict, dict):
            return value_dict.get(lang, value_dict.get("en", key))
    return key


def format_salary_status(key):
    """Format salary status for display"""
    lang = st.session_state.get(LANGUAGE_KEY, "kh")
    if key in SALARY_STATUS:
        value_dict = SALARY_STATUS[key]
        if isinstance(value_dict, dict):
            return value_dict.get(lang, value_dict.get("en", key))
    return key


TAX_GROUPS = [
    {
        "kh_title": "ពន្ធបុគ្គល",
        "en_title": "Individual Taxes",
        "kh_body": "ពន្ធលើប្រាក់បៀវត្ស និងពន្ធលើអចលនទ្រព្យ",
        "en_body": "Salary tax and property tax",
    },
    {
        "kh_title": "ពន្ធអាជីវកម្ម",
        "en_title": "Business Taxes",
        "kh_body": "ពន្ធលើប្រាក់ចំណេញ អាករលើតម្លៃបន្ថែម និងពន្ធប៉ាតង់",
        "en_body": "Profit tax, VAT, and patent tax",
    },
    {
        "kh_title": "ពន្ធផ្សេងៗ",
        "en_title": "Other Taxes",
        "kh_body": "ពន្ធយានយន្ត ពន្ធប្រថាប់ត្រា និងពន្ធជួល",
        "en_body": "Vehicle, stamp, and rental tax",
    },
]

SALARY_STATUS = {
    "resident": {"kh": "និវាសនជន", "en": "Resident"},
    "non_resident": {"kh": "អនិវាសនជន", "en": "Non-resident"},
}

BUSINESS_CATEGORIES = {
    "Small": {"kh": "តូច", "en": "Small"},
    "Medium": {"kh": "មធ្យម", "en": "Medium"},
    "Large": {"kh": "ធំ", "en": "Large"},
}

STAMP_TYPES = {
    "Asset transfer": {"kh": "ផ្ទេរទ្រព្យសម្បត្តិ", "en": "Asset transfer"},
    "Share transfer": {"kh": "ផ្ទេរភាគហ៊ុន", "en": "Share transfer"},
    "Government contract": {"kh": "កិច្ចសន្យារដ្ឋាភិបាល", "en": "Government contract"},
    "Document / signage (manual fee)": {"kh": "ឯកសារ ឬផ្លាកយីហោ", "en": "Document or signage"},
}

VEHICLE_MODES = {
    "ev": {"kh": "យានយន្តអគ្គិសនី", "en": "Electric vehicle"},
    "manual": {"kh": "យានយន្តផ្សេងៗ", "en": "Other vehicle"},
}

HP_BANDS = {
    "Up to 150 hp": {"kh": "រហូតដល់ 150 សេះ", "en": "Up to 150 hp"},
    "150-200 hp": {"kh": "150-200 សេះ", "en": "150-200 hp"},
    "200-250 hp": {"kh": "200-250 សេះ", "en": "200-250 hp"},
    "250-300 hp": {"kh": "250-300 សេះ", "en": "250-300 hp"},
    "Over 300 hp": {"kh": "លើស 300 សេះ", "en": "Over 300 hp"},
}

AGE_BANDS = {
    "First 5 years": {"kh": "5 ឆ្នាំដំបូង", "en": "First 5 years"},
    "6-10 years": {"kh": "6-10 ឆ្នាំ", "en": "6-10 years"},
    "11+ years": {"kh": "11 ឆ្នាំឡើងទៅ", "en": "11+ years"},
}


# ---------------------------
# Internationalization (i18n)
# ---------------------------
TRANSLATIONS = {
    "kh": {
        # Page titles
        "overview": "ទិដ្ឋភាពទូទៅ",
        "salary": "ប្រាក់បៀវត្ស",
        "property": "អចលនទ្រព្យ",
        "profit": "ប្រាក់ចំណេញ",
        "vat": "VAT",
        "patent": "ប៉ាតង់",
        "vehicle": "យានយន្ត",
        "stamp": "ប្រថាប់ត្រា",
        "rental": "ការជួល",
        
        # Tax group titles and bodies
        "individual_taxes": "ពន្ធបុគ្គល",
        "individual_taxes_desc": "ពន្ធលើប្រាក់បៀវត្ស និងពន្ធលើអចលនទ្រព្យ",
        "business_taxes": "ពន្ធអាជីវកម្ម",
        "business_taxes_desc": "ពន្ធលើប្រាក់ចំណេញ អាករលើតម្លៃបន្ថែម និងពន្ធប៉ាតង់",
        "other_taxes": "ពន្ធផ្សេងៗ",
        "other_taxes_desc": "ពន្ធយានយន្ត ពន្ធប្រថាប់ត្រា និងពន្ធជួល",
        
        # Status options
        "resident": "និវាសនជន",
        "non_resident": "អនិវាសនជន",
        
        # Business categories
        "small": "តូច",
        "medium": "មធ្យម",
        "large": "ធំ",
        
        # Vehicle modes
        "electric_vehicle": "យានយន្តអគ្គិសនី",
        "other_vehicle": "យានយន្តផ្សេងៗ",
        
        # Tax types
        "standard": "ពន្ធមូលដ្ឋាន",
        "advanced": "ពន្ធលម្អិត",
        
        # Common labels
        "calculate": "គណនាពន្ធ",
        "formula": "រូបមន្ត",
        "note": "ចំណាំ",
        "menu": "មឺនុយពន្ធ",
        "tax_menu": "មឺនុយពន្ធ",
        "calculator": "កម្មវិធីគណនាពន្ធកម្ពុជា",
        
        # Salary page
        "salary_title": "ពន្ធលើប្រាក់បៀវត្ស",
        "salary_subtitle": "និវាសនជនប្រើអត្រាកំណើនប្រចាំខែ; អនិវាសនជន និងអត្ថប្រយោជន៍បន្ថែមគិត 20%។",
        "taxpayer_type": "ប្រភេទអ្នកជាប់ពន្ធ",
        "monthly_salary": "ប្រាក់ខែប្រចាំខែ (រៀល)",
        "fringe_benefits": "អត្ថប្រយោជន៍បន្ថែមប្រចាំខែ (រៀល)",
        "cash_tax": "ពន្ធលើប្រាក់ខែ",
        "benefit_tax": "ពន្ធអត្ថប្រយោជន៍",
        "total_tax": "ពន្ធត្រូវបង់សរុប",
        "monthly": "ប្រចាំខែ",
        "annual": "ប្រចាំឆ្នាំ",
        
        # Property page
        "property_title": "ពន្ធលើអចលនទ្រព្យ",
        "property_subtitle": "គិត 0.1% ក្នុងមួយឆ្នាំលើចំនួនលើសកម្រិត 100,000,000 KHR។",
        "property_value": "តម្លៃវាយតម្លៃអចលនទ្រព្យ (រៀល)",
        "taxable_amount": "មូលដ្ឋានគិតពន្ធ",
        "above_threshold": "ចំនួនលើសកម្រិត",
        
        # Profit page
        "profit_tax": "ពន្ធលើប្រាក់ចំណេញ",
        "profit_tax_description": "គណនាពន្ធលើប្រាក់ចំណេញដោយប្រើអត្រាដែលបានជ្រើស។ អត្រាស្តង់ដារកំណត់ជា 20%។",
        "profit_title": "ពន្ធលើប្រាក់ចំណេញ",
        "profit_subtitle": "គណនាពន្ធលើប្រាក់ចំណេញដោយប្រើអត្រាដែលបានជ្រើស។ អត្រាស្តង់ដារកំណត់ជា 20%។",
        "tax_type": "ប្រភេទពន្ធ",
        "standard_tax": "ពន្ធមូលដ្ឋាន (20%)",
        "advanced_tax": "ពន្ធលម្អិត (1%)",
        "taxable_profit": "ប្រាក់ចំណេញជាប់ពន្ធ",
        "profit_tax_rate": "អត្រាពន្ធលើប្រាក់ចំណេញ",
        "tax_payable": "ពន្ធត្រូវបង់",
        "annual_income": "ចំណូលប្រចាំឆ្នាំ",
        "input_amount": "ទិន្នន័យបញ្ចូល",
        "rate": "អត្រា",
        "profit_rate": "អត្រាពន្ធលើប្រាក់ចំណេញ (%)",
        "advanced_rate": "ពន្ធលម្អិត (1%)",
        
        # VAT page
        "vat_title": "អាករលើតម្លៃបន្ថែម",
        "vat_subtitle": "VAT ត្រូវបានកំណត់ជា 10% ជាទូទៅលើទំនិញ និងសេវាកម្មភាគច្រើន។",
        "taxable_sales": "ចំនួនលក់ជាប់អាករ (រៀល)",
        "vat_rate": "អត្រា VAT",
        "vat_amount": "ចំនួន VAT",
        "total_price": "តម្លៃសរុប",
        
        # Patent page
        "patent_title": "ពន្ធប៉ាតង់",
        "patent_subtitle": "ពន្ធប្រចាំឆ្នាំដែលផ្អែកលើទំហំអាជីវកម្ម និងសាខាបន្ថែម។",
        "business_size": "ទំហំអាជីវកម្ម",
        "annual_turnover": "ចំណូលប្រចាំឆ្នាំ (រៀល)",
        "extra_branches": "សាខាបន្ថែមនៅខេត្ត ឬក្រុងផ្សេង",
        
        # Vehicle page
        "vehicle_title": "ពន្ធយានយន្ត",
        "vehicle_subtitle": "ជ្រើសយានយន្តអគ្គិសនីតាមតារាង ឬបញ្ចូលចំនួនផ្លូវការសម្រាប់យានយន្តផ្សេងៗ។",
        "vehicle_type": "ប្រភេទយានយន្ត",
        "horsepower": "កម្លាំងសេះ",
        "vehicle_age": "អាយុកាលយានយន្ត",
        
        # Stamp page
        "stamp_title": "ពន្ធប្រថាប់ត្រា",
        "stamp_subtitle": "ប្រភេទខ្លះគិតជាភាគរយ ខណៈឯកសារ ឬផ្លាកយីហោអាចបញ្ចូលតម្លៃដោយដៃ។",
        "stamp_type": "ប្រភេទពន្ធប្រថាប់ត្រា",
        "transaction_value": "តម្លៃប្រតិបត្តិការ (រៀល)",
        "stamp_fee": "ចំនួនពន្ធដោយដៃ (រៀល)",
        
        # Rental page
        "rental_title": "ពន្ធលើការជួល",
        "rental_subtitle": "គណនាលើប្រាក់ជួលសរុប ដោយ 10% សម្រាប់និវាសនជន និង 14% សម្រាប់អនិវាសនជន។",
        "landlord_status": "ស្ថានភាពម្ចាស់ផ្ទះ",
        "monthly_rent": "ប្រាក់ជួលប្រចាំខែ (រៀល)",
        "months": "ចំនួនខែ",
        "gross_rental": "ចំណូលជួលសរុប",
        
        # Overview page
        "overview_title": "ទិដ្ឋភាពទូទៅ",
        "overview_subtitle": "ជ្រើសរើសប្រភេទពន្ធពីមឺនុយខាងលើ ដើម្បីបញ្ចូលទិន្នន័យ និងមើលលទ្ធផលគណនា។",
        "calculators": "អ្វីដែលកម្មវិធីគណនា",
        "interface": "រចនាប័ទ្ម",
        "top_navigation": "មឺនុយនៅខាងលើ",
        "official_logo": "ស្លាកសញ្ញាផ្លូវការនៅខាងលើឆ្វេង",
        "language_label": "ភាសាខ្មែរជាចម្បង ជាមួយលម្អិត",
        "input_amount": "ទិន្នន័យបញ្ចូល",
        "tax_payable": "ពន្ធត្រូវបង់",
        "simplified_regime": "របមន្តសម្រាប់អាជីវកម្មតូច",
    },
    "en": {
        # Page titles
        "overview": "Overview",
        "salary": "Salary",
        "property": "Property",
        "profit": "Profit",
        "vat": "VAT",
        "patent": "Patent",
        "vehicle": "Vehicle",
        "stamp": "Stamp",
        "rental": "Rental",
        
        # Tax group titles and bodies
        "individual_taxes": "Individual Taxes",
        "individual_taxes_desc": "Salary tax and property tax",
        "business_taxes": "Business Taxes",
        "business_taxes_desc": "Profit tax, VAT, and patent tax",
        "other_taxes": "Other Taxes",
        "other_taxes_desc": "Vehicle, stamp, and rental tax",
        
        # Status options
        "resident": "Resident",
        "non_resident": "Non-resident",
        
        # Business categories
        "small": "Small",
        "medium": "Medium",
        "large": "Large",
        
        # Vehicle modes
        "electric_vehicle": "Electric vehicle",
        "other_vehicle": "Other vehicle",
        
        # Tax types
        "standard": "Standard",
        "advanced": "Advanced",
        
        # Common labels
        "calculate": "Calculate",
        "formula": "Formula",
        "note": "Note",
        "menu": "Tax menu",
        "tax_menu": "Tax menu",
        "calculator": "Cambodia Tax Calculator",
        
        # Salary page
        "salary_title": "Salary Tax",
        "salary_subtitle": "Residents use progressive monthly rates; non-residents and fringe benefits taxed at 20%.",
        "taxpayer_type": "Taxpayer type",
        "monthly_salary": "Monthly cash salary (KHR)",
        "fringe_benefits": "Monthly fringe benefits (KHR)",
        "cash_tax": "Cash salary tax",
        "benefit_tax": "Fringe benefit tax",
        "total_tax": "Total tax payable",
        "monthly": "Monthly",
        "annual": "Annual",
        
        # Property page
        "property_title": "Property Tax",
        "property_subtitle": "Taxed at 0.1% per year on amounts exceeding KHR 100,000,000.",
        "property_value": "Assessed property value (KHR)",
        "taxable_amount": "Taxable amount",
        "above_threshold": "Amount above threshold",
        
        # Profit page
        "profit_tax": "Profit Tax",
        "profit_tax_description": "Calculate profit tax using a selected rate. Standard rate is 20%.",
        "profit_title": "Profit Tax",
        "profit_subtitle": "Calculate profit tax using a selected rate. Standard rate is 20%.",
        "tax_type": "Tax type",
        "standard_tax": "Standard Tax (20%)",
        "advanced_tax": "Advanced Tax (1%)",
        "taxable_profit": "Taxable profit",
        "profit_tax_rate": "Profit tax rate",
        "tax_payable": "Tax payable",
        "annual_income": "Annual income",
        "input_amount": "Input amount",
        "rate": "Rate",
        "profit_rate": "Profit tax rate (%)",
        "advanced_rate": "Advanced (1%)",
        
        # VAT page
        "vat_title": "Value Added Tax (VAT)",
        "vat_subtitle": "VAT is set at 10% on most goods and services.",
        "taxable_sales": "Taxable sales amount (KHR)",
        "vat_rate": "VAT rate",
        "vat_amount": "VAT amount",
        "total_price": "Total price",
        
        # Patent page
        "patent_title": "Patent Tax",
        "patent_subtitle": "Annual tax based on business size and additional branches.",
        "business_size": "Business size",
        "annual_turnover": "Annual turnover (KHR)",
        "extra_branches": "Extra branches in another city/province",
        
        # Vehicle page
        "vehicle_title": "Vehicle Tax",
        "vehicle_subtitle": "Select electric vehicle by table or enter official amount for other vehicles.",
        "vehicle_type": "Vehicle type",
        "horsepower": "Horsepower band",
        "vehicle_age": "Vehicle age",
        
        # Stamp page
        "stamp_title": "Stamp Tax",
        "stamp_subtitle": "Some types are percentage-based; documents/signage can use manual entry.",
        "stamp_type": "Stamp tax type",
        "transaction_value": "Transaction value (KHR)",
        "stamp_fee": "Manual stamp tax fee (KHR)",
        
        # Rental page
        "rental_title": "Rental Tax",
        "rental_subtitle": "Calculate on gross rental at 10% for residents and 14% for non-residents.",
        "landlord_status": "Landlord status",
        "monthly_rent": "Monthly rent (KHR)",
        "months": "Number of months",
        "gross_rental": "Gross rental income",
        
        # Overview page
        "overview_title": "Overview",
        "overview_subtitle": "Select a tax type from the menu above to input data and see calculation results.",
        "calculators": "What the app calculates",
        "interface": "Interface",
        "top_navigation": "Top navigation",
        "official_logo": "Official logo in the upper-left header",
        "language_label": "Khmer-first labels with concise English",
        "input_amount": "Input amount",
        "tax_payable": "Tax payable",
        "simplified_regime": "Simplified tax regime for small businesses",
    }
}


def t(key: str) -> str:
    """Get translated text based on current language setting."""
    lang = st.session_state.get(LANGUAGE_KEY, "kh")
    return TRANSLATIONS.get(lang, {}).get(key, key)


# ---------------------------
# Tax calculation functions
# ---------------------------
def khr(value: float) -> str:
    try:
        return f"KHR {value:,.0f}"
    except (TypeError, ValueError):
        return "KHR 0"


def pct(value: float) -> str:
    return f"{value:.1f}%"


def progressive_salary_tax(monthly_salary: float) -> float:
    """
    Cambodia monthly salary tax for residents.
    Rates are applied progressively by bracket.
    """
    brackets = [
        (1_500_000, 0.00),
        (2_000_000, 0.05),
        (8_500_000, 0.10),
        (12_500_000, 0.15),
        (math.inf, 0.20),
    ]

    tax = 0.0
    previous_limit = 0.0

    for upper, rate in brackets:
        taxable_slice = max(0.0, min(monthly_salary, upper) - previous_limit)
        tax += taxable_slice * rate
        previous_limit = upper
        if monthly_salary <= upper:
            break

    return tax


def salary_tax_calculator(resident: bool, cash_salary: float, fringe_benefits: float) -> tuple[float, float, float]:
    cash_tax = progressive_salary_tax(cash_salary) if resident else cash_salary * 0.20
    fringe_tax = fringe_benefits * 0.20 if fringe_benefits > 0 else 0.0
    total = cash_tax + fringe_tax
    return cash_tax, fringe_tax, total


def property_tax(assessed_value: float) -> float:
    threshold = 100_000_000
    taxable_base = max(0.0, assessed_value - threshold)
    return taxable_base * 0.001


def profit_tax(taxable_profit: float, rate_percent: float = 20.0) -> float:
    return taxable_profit * (rate_percent / 100.0)


def advanced_tax(income: float, rate_percent: float = 1.0) -> float:
    """
    Advanced tax for business with 1% income rate.
    Used as simplified tax regime for small businesses.
    """
    return income * (rate_percent / 100.0)


def vat(amount: float, rate_percent: float = 10.0) -> float:
    return amount * (rate_percent / 100.0)


def patent_tax(category: str, turnover: float, extra_branches: int = 0) -> float:
    if category == "Small":
        base = 400_000
    elif category == "Medium":
        base = 1_200_000
    else:
        base = 5_000_000 if turnover > 10_000_000_000 else 3_000_000

    if category == "Large" and extra_branches > 0:
        base += 3_000_000 * extra_branches

    return base


def stamp_tax(kind: str, value: float, manual_fee: float = 0.0) -> float:
    rates = {
        "Asset transfer": 0.04,
        "Share transfer": 0.001,
        "Government contract": 0.001,
    }
    if kind in rates:
        return value * rates[kind]
    return manual_fee


def rental_tax(monthly_rent: float, months: int, resident: bool = True) -> float:
    annual = monthly_rent * months
    rate = 0.10 if resident else 0.14
    return annual * rate


def vehicle_tax_ev(hp_band: str, age_band: str) -> int:
    table = {
        "Up to 150 hp": {"First 5 years": 100_000, "6-10 years": 80_000, "11+ years": 60_000},
        "150-200 hp": {"First 5 years": 150_000, "6-10 years": 100_000, "11+ years": 80_000},
        "200-250 hp": {"First 5 years": 300_000, "6-10 years": 150_000, "11+ years": 100_000},
        "250-300 hp": {"First 5 years": 500_000, "6-10 years": 250_000, "11+ years": 150_000},
        "Over 300 hp": {"First 5 years": 800_000, "6-10 years": 400_000, "11+ years": 200_000},
    }
    return table[hp_band][age_band]


# ---------------------------
# UI helpers
# ---------------------------
def escape(value: object) -> str:
    return html.escape(str(value))


def image_data_uri(path: Path) -> str:
    if not path.exists():
        return ""
    encoded = base64.b64encode(path.read_bytes()).decode("ascii")
    return f"data:image/png;base64,{encoded}"


def inject_styles() -> None:
    st.markdown(
        """
        <style>
            :root {
                --tax-green: #0f5132;
                --tax-green-soft: #e8f3ec;
                --tax-gold: #b8891d;
                --tax-ink: #18251f;
                --tax-muted: #5d6b63;
                --tax-border: #d9e2dc;
                --tax-panel: #f8fbf9;
            }

            .block-container {
                padding-top: 1.4rem;
                padding-bottom: 2.5rem;
                max-width: 1180px;
            }

            [data-testid="stSidebar"] {
                display: none;
            }

            h1, h2, h3, h4, p, label, span, div {
                letter-spacing: 0;
            }

            .app-header {
                display: flex;
                align-items: center;
                gap: 1rem;
                padding: 1.3rem 1rem;
                border: 1px solid var(--tax-border);
                border-radius: 8px;
                background: #ffffff;
                box-shadow: 0 8px 24px rgba(15, 81, 50, 0.08);
                margin-bottom: 0.9rem;
            }

            .app-header img {
                width: 90px;
                height: 90px;
                object-fit: contain;
                flex: 0 0 auto;
            }

            .app-title {
                color: var(--tax-green);
                font-size: 1.55rem;
                font-weight: 800;
                line-height: 1.25;
            }

            .app-subtitle {
                color: var(--tax-muted);
                font-size: 0.95rem;
                margin-top: 0.2rem;
            }

            .section-title {
                margin: 1.15rem 0 0.45rem;
            }

            .section-title h2 {
                color: var(--tax-ink);
                font-size: 1.35rem;
                font-weight: 800;
                margin: 0;
            }

            .section-title p {
                color: var(--tax-muted);
                margin: 0.25rem 0 0;
                font-size: 0.95rem;
            }

            .info-card,
            .result-card {
                min-height: 116px;
                padding: 1rem 1.05rem;
                border: 1px solid var(--tax-border);
                border-radius: 8px;
                background: #ffffff;
                box-shadow: 0 8px 22px rgba(24, 37, 31, 0.05);
            }

            .info-card {
                background: var(--tax-panel);
            }

            .card-title {
                color: var(--tax-green);
                font-weight: 800;
                font-size: 0.98rem;
                line-height: 1.35;
            }

            .card-body {
                color: var(--tax-muted);
                margin-top: 0.45rem;
                font-size: 0.9rem;
                line-height: 1.5;
            }

            .result-label {
                color: var(--tax-muted);
                font-size: 0.88rem;
                line-height: 1.45;
            }

            .result-value {
                color: var(--tax-green);
                font-size: 1.45rem;
                font-weight: 800;
                line-height: 1.3;
                margin-top: 0.35rem;
                overflow-wrap: anywhere;
            }

            .result-note {
                color: var(--tax-muted);
                font-size: 0.86rem;
                line-height: 1.45;
                margin-top: 0.35rem;
            }

            .source-note {
                color: var(--tax-muted);
                border-left: 3px solid var(--tax-gold);
                padding: 0.6rem 0.85rem;
                background: #fffaf0;
                border-radius: 6px;
                font-size: 0.9rem;
                line-height: 1.5;
                margin-top: 1rem;
            }

            div[data-testid="stSegmentedControl"] {
                width: 100%;
                margin-bottom: 0.35rem;
            }

            div[data-testid="stSegmentedControl"] div[role="radiogroup"] {
                flex-wrap: wrap;
                gap: 0.35rem;
            }

            .stButton button,
            .stFormSubmitButton button {
                background: var(--tax-green);
                color: #ffffff;
                border: 1px solid var(--tax-green);
                border-radius: 6px;
                font-weight: 700;
            }

            .stButton button:hover,
            .stFormSubmitButton button:hover {
                background: #0a3f27;
                color: #ffffff;
                border-color: #0a3f27;
            }

            @media (max-width: 720px) {
                .block-container {
                    padding-left: 1rem;
                    padding-right: 1rem;
                }

                .app-header {
                    align-items: flex-start;
                    gap: 0.75rem;
                }

                .app-header img {
                    width: 54px;
                    height: 54px;
                }

                .app-title {
                    font-size: 1.18rem;
                }

                .app-subtitle {
                    font-size: 0.86rem;
                }
            }
        </style>
        """,
        unsafe_allow_html=True,
    )


def render_header() -> None:
    logo_html = ""
    logo_src = image_data_uri(LOGO_PATH)
    if logo_src:
        logo_html = f'<img src="{logo_src}" alt="General Department of Taxation logo">'

    # Initialize language in session state
    if LANGUAGE_KEY not in st.session_state:
        st.session_state[LANGUAGE_KEY] = "kh"
    
    current_lang = st.session_state[LANGUAGE_KEY]

    st.markdown(
        f"""
        <div class="app-header">
            {logo_html}
            <div>
                <div class="app-title">{APP_TITLE_KM if current_lang == 'kh' else APP_TITLE_EN}</div>
                <div class="app-subtitle">{APP_TITLE_EN if current_lang == 'kh' else APP_TITLE_KM}</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    
    # Language switcher
    col1, col2, col3 = st.columns([0.8, 0.1, 0.1])
    with col3:
        lang_btn_label = "EN" if current_lang == "kh" else "ខ្មែរ"
        if st.button(lang_btn_label, use_container_width=True):
            st.session_state[LANGUAGE_KEY] = "en" if st.session_state[LANGUAGE_KEY] == "kh" else "kh"
            st.rerun()


def render_section(title: str, subtitle: str = "") -> None:
    st.markdown(
        f"""
        <div class="section-title">
            <h2>{escape(title)}</h2>
            <p>{escape(subtitle)}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_info_card(title: str, body: str) -> None:
    st.markdown(
        f"""
        <div class="info-card">ញ្ចូលចំនួនផ្លូវការសម្រាប់យានយន្តផ្សេងៗ។",
        "vehicle_type": "ប្រភេទយានយន្ត",
        "horsepower": "កម្លាំងសេះ",
        "vehicle_age": "អាយុកាលយានយន្ត",
        
        # Stamp page
        "stamp_title": "ពន្ធប្រថាប់ត្រា",
        "stamp_subtitle": "ប្រភេទខ្លះគិតជាភាគរយ ខណៈឯកសារ ឬផ្លាកយីហោអាចបញ្ចូលតម្លៃដោយដៃ។",
        "stamp_type": "ប្រភេទពន្ធប្រថាប់ត្រា",
        "transaction_value": "តម្លៃប្រតិបត្តិការ (រៀល)",
            <div class="card-title">{escape(title)}</div>
            <div class="card-body">{escape(body)}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_result_card(title: str, amount: float, subtitle: str = "") -> None:
    st.markdown(
        f"""
        <div class="result-card">
            <div class="result-label">{escape(title)}</div>
            <div class="result-value">{escape(khr(amount))}</div>
            <div class="result-note">{escape(subtitle)}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_text_result_card(title: str, value: str, subtitle: str = "") -> None:
    st.markdown(
        f"""
        <div class="result-card">
            <div class="result-label">{escape(title)}</div>
            <div class="result-value">{escape(value)}</div>
            <div class="result-note">{escape(subtitle)}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )



# ---------------------------
# Page renderers
# ---------------------------
def render_salary_page() -> None:
    lang = st.session_state.get(LANGUAGE_KEY, "kh")
    
    render_section(
        t("salary_title"),
        t("salary_subtitle"),
    )

    c1, c2 = st.columns([1.05, 0.95])
    with c1:
        with st.form("salary_form"):
            # Build status options with translations
            status_options = {
                "resident": t("resident"),
                "non_resident": t("non_resident"),
            }
            resident_key = st.selectbox(
                t("taxpayer_type"),
                list(status_options.keys()),
                format_func=lambda x: status_options[x],
            )
            cash_salary = st.number_input(
                t("monthly_salary") + " (KHR)" if lang == "kh" else t("monthly_salary") + " (KHR)",
                min_value=0.0,
                step=100000.0,
                value=3000000.0,
            )
            fringe = st.number_input(
                t("fringe_benefits") + " (KHR)" if lang == "kh" else t("fringe_benefits") + " (KHR)",
                min_value=0.0,
                step=100000.0,
                value=0.0,
            )
            submitted = st.form_submit_button(t("calculate"))

        if submitted:
            cash_tax, fringe_tax, total = salary_tax_calculator(resident_key == "resident", cash_salary, fringe)
            annual_tax = total * 12
            m1, m2, m3 = st.columns(3)
            with m1:
                render_result_card(t("cash_tax"), cash_tax, t("monthly"))
            with m2:
                render_result_card(t("benefit_tax"), fringe_tax, "20%" if lang == "en" else "20%")
            with m3:
                render_result_card(t("total_tax"), total, t("monthly"))

            result_msg = t("annual") if lang == "en" else "ប្រចាំឆ្នាំ"
            st.success(f"{result_msg}: {khr(annual_tax)}")

    with c2:
        render_section(t("formula"), "")
        if resident_key == "resident":
            if lang == "kh":
                st.markdown(
                    """
                    អត្រាកំណើនប្រចាំខែ:
                    - 0 ដល់ 1,500,000 KHR: 0%
                    - 1,500,001 ដល់ 2,000,000 KHR: 5%
                    - 2,000,001 ដល់ 8,500,000 KHR: 10%
                    - 8,500,001 ដល់ 12,500,000 KHR: 15%
                    - លើស 12,500,000 KHR: 20%
                    """
                )
            else:
                st.markdown(
                    """
                    Progressive monthly brackets:
                    - 0 to 1,500,000 KHR: 0%
                    - 1,500,001 to 2,000,000 KHR: 5%
                    - 2,000,001 to 8,500,000 KHR: 10%
                    - 8,500,001 to 12,500,000 KHR: 15%
                    - Above 12,500,000 KHR: 20%
                    """
                )
        else:
            if lang == "kh":
                st.markdown("អនិវាសនជន: ប្រាក់ខែប្រចាំខែ x 20%")
            else:
                st.markdown("Non-resident: Monthly salary x 20%")
        if lang == "kh":
            st.markdown("អត្ថប្រយោជន៍បន្ថែម: គិត 20% ប្រសិនបើមាន។")
        else:
            st.markdown("Fringe benefits: 20% if applicable.")



def render_property_page() -> None:
    lang = st.session_state.get(LANGUAGE_KEY, "kh")
    
    render_section(
        t("property_title"),
        t("property_subtitle"),
    )

    c1, c2 = st.columns([1.05, 0.95])
    with c1:
        with st.form("property_form"):
            assessed_value = st.number_input(
                t("property_value") + " (KHR)",
                min_value=0.0,
                step=1000000.0,
                value=150000000.0,
            )
            submitted = st.form_submit_button(t("calculate"))

        if submitted:
            tax = property_tax(assessed_value)
            base = max(0.0, assessed_value - 100_000_000)
            m1, m2 = st.columns(2)
            with m1:
                render_result_card(t("taxable_amount"), base, t("above_threshold"))
            with m2:
                note = "0.1% annual" if lang == "en" else "0.1% ប្រចាំឆ្នាំ"
                render_result_card(t("total_tax"), tax, note)

    with c2:
        lang = st.session_state.get(LANGUAGE_KEY, "kh")
        render_section(t("formula"), "")
        st.code("Property Tax = max(0, Assessed Value - 100,000,000 KHR) x 0.1%", language="text")
        if lang == "kh":
            st.markdown(
                """
                ចំណាំ:
                - អ្នកប្រើបញ្ចូលតម្លៃវាយតម្លៃ
                - តម្លៃផ្លូវការអាចមកពីការវាយតម្លៃរបស់អាជ្ញាធរពន្ធ
                - តម្លៃក្រោម ឬស្មើកម្រិតនេះមិនមានពន្ធ
                """
            )
        else:
            st.markdown(
                """
                Notes:
                - User enters assessed value.
                - Official valuation may come from the tax authority.
                - Values at or below the threshold are exempt.
                """
            )


def render_profit_page() -> None:
    lang = st.session_state.get(LANGUAGE_KEY, "kh")
    render_section(
        t("profit_tax"),
        t("profit_tax_description"),
    )

    c1, c2 = st.columns([1.05, 0.95])
    with c1:
        with st.form("profit_form"):
            tax_type = st.radio(
                t("tax_type"),
                ["standard", "advanced"],
                format_func=lambda x: t("standard_tax") if x == "standard" else t("advanced_tax"),
                horizontal=True,
            )
            
            if tax_type == "standard":
                taxable_profit = st.number_input(
                    t("taxable_profit") + " (KHR)",
                    min_value=0.0,
                    step=1000000.0,
                    value=10000000.0,
                )
                rate = st.slider(t("profit_tax_rate") + " (%)", 0.0, 35.0, 20.0, 0.5)
                submitted = st.form_submit_button(t("calculate"))

                if submitted:
                    tax = profit_tax(taxable_profit, rate)
                    m1, m2 = st.columns(2)
                    with m1:
                        render_result_card(t("taxable_profit"), taxable_profit, t("input_amount"))
                    with m2:
                        render_result_card(t("tax_payable"), tax, f"{t('rate')}: {pct(rate)}")
            else:
                annual_income = st.number_input(
                    t("annual_income") + " (KHR)",
                    min_value=0.0,
                    step=1000000.0,
                    value=10000000.0,
                )
                submitted = st.form_submit_button(t("calculate"))

                if submitted:
                    tax = advanced_tax(annual_income, 1.0)
                    m1, m2 = st.columns(2)
                    with m1:
                        render_result_card(t("annual_income"), annual_income, t("input_amount"))
                    with m2:
                        render_result_card(t("advanced_tax"), tax, f"{t('rate')}: 1%")

    with c2:
        render_section(t("formula"), "")
        if tax_type == "standard":
            st.code("Profit Tax = Taxable Profit x Tax Rate", language="text")
            if lang == "kh":
                st.markdown("អាចកែអត្រា ដើម្បីបង្ហាញករណីពិសេស។")
            else:
                st.markdown("Adjust the rate for special examples.")
        else:
            st.code("Advanced Tax = Annual Income x 1%", language="text")
            if lang == "kh":
                st.markdown("ពន្ធលម្អិត - របៀបរបស់ពន្ធដែលសាមញ្ញសម្រាប់អាជីវកម្មតូច។")
            else:
                st.markdown("Advanced tax: Simplified tax regime for small businesses.")



def render_vat_page() -> None:
    lang = st.session_state.get(LANGUAGE_KEY, "kh")
    
    render_section(
        t("vat_title"),
        t("vat_subtitle"),
    )

    c1, c2 = st.columns([1.05, 0.95])
    with c1:
        with st.form("vat_form"):
            amount = st.number_input(
                t("taxable_sales") + " (KHR)",
                min_value=0.0,
                step=100000.0,
                value=5000000.0,
            )
            rate = st.selectbox(t("vat_rate"), [10.0, 0.0], format_func=lambda x: f"{x:.0f}%")
            submitted = st.form_submit_button(t("calculate"))

        if submitted:
            tax = vat(amount, rate)
            total = amount + tax
            m1, m2, m3 = st.columns(3)
            with m1:
                render_result_card(t("vat_amount"), tax, f"Rate: {pct(rate)}")
            with m2:
                render_result_card(t("total_price"), total, t("taxable_sales"))
            with m3:
                render_result_card(t("taxable_sales"), amount, "Before VAT")

    with c2:
        render_section(t("formula"), "")
        if lang == "kh":
            st.code("VAT = Taxable Amount x VAT Rate", language="text")
            st.markdown("ប្រើ 0% សម្រាប់ឧទាហរណ៍ zero-rated")
        else:
            st.code("VAT = Taxable Amount x VAT Rate", language="text")
            st.markdown("Use 0% for a zero-rated example.")


def render_patent_page() -> None:
    lang = st.session_state.get(LANGUAGE_KEY, "kh")
    
    render_section(
        t("patent_title"),
        t("patent_subtitle"),
    )

    c1, c2 = st.columns([1.05, 0.95])
    with c1:
        with st.form("patent_form"):
            category = st.selectbox(
                t("business_size"),
                list(BUSINESS_CATEGORIES),
                format_func=format_business_category,
            )
            turnover = st.number_input(
                t("annual_turnover") + " (KHR)",
                min_value=0.0,
                step=1000000.0,
                value=0.0,
            )
            extra_branches = st.number_input(
                t("extra_branches"),
                min_value=0,
                step=1,
                value=0,
            )
            submitted = st.form_submit_button(t("calculate"))

        if submitted:
            tax = patent_tax(category, turnover, int(extra_branches))
            m1, m2 = st.columns(2)
            with m1:
                note = "Annual fixed tax" if lang == "en" else "ប្រចាំឆ្នាំ"
                render_result_card(t("patent_title"), tax, note)
            with m2:
                note = "Used for calculation" if lang == "en" else "ប្រើសម្រាប់គណនា"
                category_display = BUSINESS_CATEGORIES[category][lang] if isinstance(BUSINESS_CATEGORIES[category], dict) else BUSINESS_CATEGORIES[category]
                render_text_result_card(
                    "Selected category",
                    category_display,
                    note,
                )

    with c2:
        if lang == "kh":
            render_section("ចំនួនថេរ", "")
            st.markdown(
                """
                - តូច: KHR 400,000 ក្នុងមួយឆ្នាំ
                - មធ្យម: KHR 1,200,000 ក្នុងមួយឆ្នាំ
                - ធំ: KHR 3,000,000 ក្នុងមួយឆ្នាំ
                - ធំ និងចំណូលលើស KHR 10 ពាន់លាន: KHR 5,000,000 ក្នុងមួយឆ្នាំ
                - សាខាបន្ថែម: +KHR 3,000,000
                """
            )
        else:
            render_section("Fixed amounts", "")
            st.markdown(
                """
                - Small: KHR 400,000 per year
                - Medium: KHR 1,200,000 per year
                - Large: KHR 3,000,000 per year
                - Large + turnover > KHR 10B: KHR 5,000,000 per year
                - Extra branch: +KHR 3,000,000
                """
            )


def render_vehicle_page() -> None:
    lang = st.session_state.get(LANGUAGE_KEY, "kh")
    
    render_section(
        t("vehicle_title"),
        t("vehicle_subtitle"),
    )

    mode = st.radio(
        t("vehicle_type"),
        list(VEHICLE_MODES),
        format_func=format_vehicle_mode,
        horizontal=True,
    )

    c1, c2 = st.columns([1.05, 0.95])
    with c1:
        with st.form("vehicle_form"):
            if mode == "ev":
                hp_band = st.selectbox(t("horsepower"), list(HP_BANDS), format_func=format_hp_band)
                age_band = st.selectbox(t("vehicle_age"), list(AGE_BANDS), format_func=format_age_band)
                tax = vehicle_tax_ev(hp_band, age_band)
                manual_amount = 0.0
            else:
                hp_band = ""
                age_band = ""
                tax = 0.0
                manual_label = "ចំនួនពន្ធប្រចាំឆ្នាំផ្លូវការ" if lang == "kh" else "Official annual tax amount"
                manual_amount = st.number_input(
                    manual_label + " (KHR)",
                    min_value=0.0,
                    step=10000.0,
                    value=0.0,
                )

            submitted = st.form_submit_button(t("calculate"))

        if submitted:
            if mode == "ev":
                hp_display = HP_BANDS[hp_band][lang] if isinstance(HP_BANDS[hp_band], dict) else HP_BANDS[hp_band]
                age_display = AGE_BANDS[age_band][lang] if isinstance(AGE_BANDS[age_band], dict) else AGE_BANDS[age_band]
                render_result_card(
                    "Annual vehicle tax",
                    tax,
                    f"{hp_display}, {age_display}",
                )
            else:
                vehicle_tax_label = "ពន្ធយានយន្តប្រចាំឆ្នាំ" if lang == "kh" else "Annual vehicle tax"
                amount_label = "ចំនួនផ្លូវការដែលបានបញ្ចូល" if lang == "kh" else "Entered official amount"
                render_result_card(
                    vehicle_tax_label,
                    manual_amount,
                    amount_label,
                )

    with c2:
        ev_rates_label = "អត្រា EV" if lang == "kh" else "EV rates"
        render_section(ev_rates_label, "")
        if lang == "kh":
            st.markdown(
                """
                - រហូតដល់ 150 hp: 100,000 / 80,000 / 60,000 KHR
                - 150-200 hp: 150,000 / 100,000 / 80,000 KHR
                - 200-250 hp: 300,000 / 150,000 / 100,000 KHR
                - 250-300 hp: 500,000 / 250,000 / 150,000 KHR
                - លើស 300 hp: 800,000 / 400,000 / 200,000 KHR
                """
            )
        else:
            st.markdown(
                """
                - Up to 150 hp: 100,000 / 80,000 / 60,000 KHR
                - 150-200 hp: 150,000 / 100,000 / 80,000 KHR
                - 200-250 hp: 300,000 / 150,000 / 100,000 KHR
                - 250-300 hp: 500,000 / 250,000 / 150,000 KHR
                - Over 300 hp: 800,000 / 400,000 / 200,000 KHR
                """
            )


def render_stamp_page() -> None:
    lang = st.session_state.get(LANGUAGE_KEY, "kh")
    
    render_section(
        t("stamp_title"),
        t("stamp_subtitle"),
    )

    c1, c2 = st.columns([1.05, 0.95])
    with c1:
        with st.form("stamp_form"):
            kind = st.selectbox(t("stamp_type"), list(STAMP_TYPES), format_func=format_stamp_type)
            if kind == "Document / signage (manual fee)":
                value = 0.0
                manual_fee = st.number_input(
                    t("stamp_fee") + " (KHR)",
                    min_value=0.0,
                    step=10000.0,
                    value=0.0,
                )
            else:
                value = st.number_input(
                    t("transaction_value") + " (KHR)",
                    min_value=0.0,
                    step=100000.0,
                    value=1000000.0,
                )
                manual_fee = 0.0
            submitted = st.form_submit_button(t("calculate"))

        if submitted:
            tax = stamp_tax(kind, value, manual_fee)
            kind_display = STAMP_TYPES[kind][lang] if isinstance(STAMP_TYPES[kind], dict) else STAMP_TYPES[kind]
            render_result_card(t("total_tax"), tax, kind_display)

    with c2:
        common_rates_label = "អត្រាទូទៅ" if lang == "kh" else "Common rates"
        render_section(common_rates_label, "")
        if lang == "kh":
            st.markdown(
                """
                - ផ្ទេរទ្រព្យសម្បត្តិ: 4%
                - ផ្ទេរភាគហ៊ុន: 0.1%
                - កិច្ចសន្យារដ្ឋាភិបាល: 0.1%
                - ឯកសារ ឬផ្លាកយីហោ: បញ្ចូលតម្លៃដោយដៃ
                """
            )
        else:
            st.markdown(
                """
                - Asset transfer: 4%
                - Share transfer: 0.1%
                - Government contract: 0.1%
                - Document or signage: Manual entry
                """
            )


def render_rental_page() -> None:
    lang = st.session_state.get(LANGUAGE_KEY, "kh")
    
    render_section(
        t("rental_title"),
        t("rental_subtitle"),
    )

    c1, c2 = st.columns([1.05, 0.95])
    with c1:
        with st.form("rental_form"):
            landlord_key = st.selectbox(
                t("landlord_status"),
                list(SALARY_STATUS),
                format_func=format_salary_status,
            )
            monthly_rent = st.number_input(
                t("monthly_rent") + " (KHR)",
                min_value=0.0,
                step=100000.0,
                value=2000000.0,
            )
            months = st.number_input(t("months"), min_value=1, max_value=12, step=1, value=12)
            submitted = st.form_submit_button(t("calculate"))

        if submitted:
            tax = rental_tax(monthly_rent, int(months), resident=(landlord_key == "resident"))
            annual = monthly_rent * int(months)
            m1, m2 = st.columns(2)
            with m1:
                note = "Monthly rent x months" if lang == "en" else "ប្រាក់ជួល x ខែ"
                render_result_card(t("gross_rental"), annual, note)
            with m2:
                note = "On gross rental" if lang == "en" else "គិតលើចំណូលជួលសរុប"
                render_result_card(t("total_tax"), tax, note)

    with c2:
        render_section(t("formula"), "")
        if landlord_key == "resident":
            if lang == "kh":
                st.code("Rental Tax = Gross Rental x 10%", language="text")
                st.markdown("ប្រើសម្រាប់ឧទាហរណ៍បុគ្គល ឬក្រុមហ៊ុន")
            else:
                st.code("Rental Tax = Gross Rental x 10%", language="text")
                st.markdown("Useful for individual or company examples.")
        else:
            if lang == "kh":
                st.code("Rental Tax = Gross Rental x 14%", language="text")
                st.markdown("ប្រើសម្រាប់ឧទាហរណ៍បុគ្គល ឬក្រុមហ៊ុន")
            else:
                st.code("Rental Tax = Gross Rental x 14%", language="text")
                st.markdown("Useful for individual or company examples.")


NAV_ITEMS = {
    "salary": {"label_key": "salary", "renderer": render_salary_page},
    "property": {"label_key": "property", "renderer": render_property_page},
    "profit": {"label_key": "profit", "renderer": render_profit_page},
    "vat": {"label_key": "vat", "renderer": render_vat_page},
    "patent": {"label_key": "patent", "renderer": render_patent_page},
    "vehicle": {"label_key": "vehicle", "renderer": render_vehicle_page},
    "stamp": {"label_key": "stamp", "renderer": render_stamp_page},
    "rental": {"label_key": "rental", "renderer": render_rental_page},
}


# ---------------------------
# App entrypoint
# ---------------------------
def main() -> None:
    inject_styles()
    render_header()

    selected_key = st.segmented_control(
        t("tax_menu"),
        list(NAV_ITEMS),
        default="salary",
        format_func=lambda key: t(NAV_ITEMS[key]["label_key"]),
        label_visibility="collapsed",
        width="stretch",
    )

    st.divider()
    NAV_ITEMS[selected_key or "salary"]["renderer"]()

    st.divider()
    lang = st.session_state.get(LANGUAGE_KEY, "kh")
    if lang == "kh":
        st.caption(f"{t('calculator')} | Streamlit")
    else:
        st.caption(f"{t('calculator')} | Streamlit")


if __name__ == "__main__":
    main()
