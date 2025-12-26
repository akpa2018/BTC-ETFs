import streamlit as st
import requests
import pandas as pd
import numpy as np

# Fetch BTC price
def fetch_btc_price():
    url = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd"
    data = requests.get(url).json()
    return data['bitcoin']['usd']

st.title("Live Bitcoin Price & Regime Dashboard")

btc_price = fetch_btc_price()
st.metric("BTC Price (USD)", f"${btc_price:,.2f}")

# Placeholder for regime logic
st.subheader("Regime Map (Sample)")
regimes = ["Bullish", "Neutral", "Bearish"]
current_regime = np.random.choice(regimes)
st.write(f"Current regime: **{current_regime}**")

# Optional: embed free flows tracker
st.markdown(
    "[View Live ETF Flows Tracker](https://coinflows.org/?utm_source=chatgpt.com)"
)
