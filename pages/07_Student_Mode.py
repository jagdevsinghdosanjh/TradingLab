import streamlit as st
import pandas as pd

st.set_page_config(page_title="Student Mode", layout="wide")
st.title("🎓 Student Mode — Apprentice View")

try:
    df = pd.read_csv("journal.csv")
except FileNotFoundError:
    df = pd.DataFrame(columns=["Trade ID", "Symbol", "Direction", "R-Multiple", "Notes"])

st.dataframe(df[["Trade ID", "Symbol", "Direction", "R-Multiple", "Notes"]], use_container_width=True)

st.subheader("🌟 Lesson of the Day")
st.markdown("Reflect on one trade that taught you something meaningful.")

# import streamlit as st

# st.set_page_config(page_title="Student Mode", layout="wide")
# st.title("🎓 Student Mode — Apprentice View")

# st.markdown("Simplified interface for classroom use. Focus on clarity, safety, and joy.")
