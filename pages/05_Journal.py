import streamlit as st
import pandas as pd
from core.utils import format_datetime

st.set_page_config(page_title="Trade Journal", layout="wide")
st.title("📓 Trade Journal — The Temple of Reflection")

try:
    df = pd.read_csv("journal.csv")
except FileNotFoundError:
    df = pd.DataFrame(columns=["Trade ID", "Symbol", "Direction", "Entry", "Exit", "Stop Loss", "R-Multiple", "Notes", "Timestamp"])

st.dataframe(df, use_container_width=True)

st.subheader("🪞 Add Reflection")
with st.form("journal_form"):
    trade_id = st.text_input("Trade ID")
    notes = st.text_area("What did you learn?")
    submitted = st.form_submit_button("Save Reflection")

    if submitted and trade_id:
        ts = format_datetime()
        new_row = pd.DataFrame([[trade_id, "", "", "", "", "", "", notes, ts]], columns=df.columns)
        df = pd.concat([df, new_row], ignore_index=True)
        df.to_csv("journal.csv", index=False)
        st.success("Reflection saved.")

st.download_button("📥 Export Journal as CSV", data=df.to_csv(index=False), file_name="trading_journal.csv", mime="text/csv")

# # pages/05_Journal.py

# import streamlit as st
# import pandas as pd
# from core.utils import format_datetime
# from core.utils import format_currency #noqa

# st.set_page_config(page_title="Trade Journal", layout="wide")
# st.title("📓 Trade Journal — The Temple of Reflection")

# # Load journal data (replace with DB or CSV later)
# try:
#     df = pd.read_csv("journal.csv")
# except FileNotFoundError:
#     df = pd.DataFrame(columns=["Trade ID", "Symbol", "Direction", "Entry", "Exit", "Stop Loss", "R-Multiple", "Notes", "Timestamp"])

# # Display journal
# st.dataframe(df, width='stretch')

# # Add new reflection
# st.subheader("🪞 Add Reflection")
# with st.form("journal_form"):
#     trade_id = st.text_input("Trade ID")
#     notes = st.text_area("What did you learn?")
#     submitted = st.form_submit_button("Save Reflection")

#     if submitted and trade_id:
#         ts = format_datetime()
#         new_row = pd.DataFrame([[trade_id, "", "", "", "", "", "", notes, ts]], columns=df.columns)
#         df = pd.concat([df, new_row], ignore_index=True)
#         df.to_csv("journal.csv", index=False)
#         st.success("Reflection saved.")

# # Export option
# st.download_button("📥 Export Journal as CSV", data=df.to_csv(index=False), file_name="trading_journal.csv", mime="text/csv")
