import streamlit as st
import plotly.graph_objects as go
from pandas import DataFrame

from utils.data_loader import load_price_data
from indicators.heikin_ashi import compute_heikin_ashi
from indicators.supertrend import compute_supertrend
from utils.backtest import backtest_strategy
from utils.alerts import generate_alert 
from utils.ui_components import render_header, render_footer

st.set_page_config(page_title="Trading Lab", layout="wide")
render_header()

st.sidebar.title("🧭 Realms of Trading Lab")
st.sidebar.markdown("Welcome, Navigator Jagdev!")

st.markdown("# 🧪 Trading Lab Cockpit")
st.markdown("Choose a realm from the sidebar to begin your journey.")

st.title("Welcome to TradingLab - Heikin-Ashi + Supertrend Trading Lab")
st.write("This is your mythic trading dashboard.")

# Sidebar
# /ticker = st.sidebar.text_input("Symbol", "AAPL")
ticker_options = [
    "AAPL", "MSFT", "GOOGL", "TSLA", "AMZN", "META", "NFLX", "NVDA",
    "RELIANCE.NS", "TCS.NS", "INFY.NS", "HDFCBANK.NS", "ICICIBANK.NS", "SBIN.NS",
    "KOTAKBANK.NS", "MARUTI.NS", "TATAMOTORS.NS", "ADANIENT.NS", "HINDUNILVR.NS"
]

ticker = st.sidebar.selectbox("Choose Symbol", ticker_options, index=0)

st.sidebar.markdown("### Strategy Settings")
atr_period = st.sidebar.slider("ATR Period", 5, 30, 10)
multiplier = st.sidebar.slider("Supertrend Multiplier", 1.0, 5.0, 3.0, 0.1)
risk_percent = st.sidebar.slider("Risk % per Trade", 0.5, 5.0, 1.0, 0.1)

# Load data
df: DataFrame | None = load_price_data(ticker)

if df is None:
    st.error("No valid OHLC data returned. Try another symbol.")
    st.stop()

# Indicators
df = compute_heikin_ashi(df)
df = compute_supertrend(df, atr_period=atr_period, multiplier=multiplier)

# Chart
fig = go.Figure(data=[go.Candlestick(
    x=df.index,
    open=df['Ha_open'],
    high=df['Ha_high'],
    low=df['Ha_low'],
    close=df['Ha_close'],
    name="Heikin Ashi"
)])

fig.add_trace(go.Scatter(
    x=df.index,
    y=df['Supertrend'],
    line=dict(color="green"),
    name="Supertrend"
))

st.plotly_chart(fig, use_container_width=True)

# Backtest
results = backtest_strategy(df)
st.subheader("Backtest Results")
st.write(results)

# Alerts
alert = generate_alert(ticker, "NSE", "BUY", qty=10)
st.subheader("Generated Alert JSON")
st.json(alert)
render_footer()
