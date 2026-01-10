import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Chart Realm", layout="wide")
st.title("📊 Chart Realm — The Seer’s Observatory")
st.markdown("This is where we read the market’s whispers.")

# Symbol selector
symbol = st.selectbox("Choose symbol to view:", ["NIFTY", "BANKNIFTY", "RELIANCE", "TCS", "INFY"])

# TradingView iframe embed
tv_url = f"https://tv.dhan.co/?symbol={symbol}"
components.iframe(tv_url, height=600, scrolling=True)

# Setup capture
st.subheader("🪄 Capture Setup")
setup_notes = st.text_area("Describe the setup or insight:")
if st.button("Log Setup"):
    st.success(f"Setup for {symbol} logged.")
    # You can later save this to a CSV or journal


# import streamlit as st

# st.set_page_config(page_title="Chart Realm", layout="wide")
# st.title("📊 Chart Realm — The Seer’s Observatory")

# st.markdown("This is where we read the market’s whispers. Add TradingView iframe or chart logic here.")
