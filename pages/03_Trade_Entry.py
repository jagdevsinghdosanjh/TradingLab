import streamlit as st
from core.risk import calculate_position_size
from core.utils import generate_trade_id, format_datetime
import pandas as pd #noqa

st.set_page_config(page_title="Trade Entry", layout="wide")
st.title("📝 Trade Entry — The Ritual of Commitment")

with st.form("trade_entry"):
    symbol = st.selectbox("Symbol", ["NIFTY", "BANKNIFTY", "RELIANCE"])
    direction = st.radio("Direction", ["Long", "Short"])
    entry = st.number_input("Entry Price")
    stop_loss = st.number_input("Stop-loss Price")
    target = st.number_input("Target Price")
    capital = st.number_input("Capital (₹)", value=100000)
    risk_per_trade = st.number_input("Risk per trade (₹)", value=2000)
    lot_size = st.number_input("Lot size", value=25)
    submitted = st.form_submit_button("Commit Trade")

    if submitted:
        sl_points = abs(entry - stop_loss)
        lots = calculate_position_size(capital, risk_per_trade, sl_points, lot_size)
        trade_id = generate_trade_id(symbol)
        ts = format_datetime()
        st.success(f"Trade {trade_id} committed with {lots} lots.")
        # Save to journal.csv (optional)

# import streamlit as st

# st.set_page_config(page_title="Trade Entry", layout="wide")
# st.title("✍️ Trade Entry — The Ritual of Commitment")

# st.markdown("Enter trade details manually or simulate a new position.")
