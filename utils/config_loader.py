import json
import streamlit as st
from pathlib import Path

CONFIG_PATH = Path("data/tax_rates.json")


@st.cache_data
def load_tax_config() -> dict:

    if not CONFIG_PATH.exists():
        raise FileNotFoundError(
            f"Configuration file not found: {CONFIG_PATH}"
        )

    with open(CONFIG_PATH, "r", encoding="utf-8") as f:
        config = json.load(f)

    return config