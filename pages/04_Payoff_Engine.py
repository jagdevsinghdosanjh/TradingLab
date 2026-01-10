import streamlit as st
import matplotlib.pyplot as plt
from core.payoff import option_payoff

st.set_page_config(page_title="Payoff Engine", layout="wide")
st.title("📈 Payoff Engine — The Oracle of Outcomes")

strike = st.number_input("Strike Price", value=22500)
premium = st.number_input("Premium Received/Paid", value=120)
option_type = st.radio("Option Type", ["call", "put"])
position = st.radio("Position", ["sell", "buy"])
spot_range = list(range(strike - 500, strike + 500, 50))

payoff = option_payoff(strike, premium, spot_range, option_type, position)

fig, ax = plt.subplots()
ax.plot(spot_range, payoff, label="Payoff")
ax.axhline(0, color="gray", linestyle="--")
ax.set_xlabel("Spot Price")
ax.set_ylabel("Profit / Loss")
ax.set_title("Option Payoff Diagram")
st.pyplot(fig)

# import streamlit as st

# st.set_page_config(page_title="Payoff Engine", layout="wide")
# st.title("📈 Payoff Engine — The Oracle of Outcomes")

# st.markdown("Visualize option payoffs and risk zones. Use `core.payoff` for logic.")
