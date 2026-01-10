import streamlit as st
from core.risk import calculate_position_size

st.set_page_config(page_title="Control Deck", layout="wide")
st.title("🧮 Control Deck — The Hall of Commitments")
st.markdown("This is where trades are placed, margins checked, and positions honored.")

capital = st.number_input("Total capital (₹)", value=100000)
risk_per_trade = st.number_input("Risk per trade (₹)", value=2000)
stop_loss_points = st.number_input("Stop-loss points", value=20)
lot_size = st.number_input("Lot size", value=25)

lots = calculate_position_size(capital, risk_per_trade, stop_loss_points, lot_size)
st.metric("Max Tradable Lots", lots)

# import streamlit as st

# st.set_page_config(page_title="Control Deck", layout="wide")
# st.title("🧮 Control Deck — The Hall of Commitments")

# st.markdown("This is where trades are placed, margins checked, and positions honored.")
