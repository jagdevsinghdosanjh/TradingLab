import streamlit as st

st.set_page_config(page_title="Rituals & Storytelling", layout="wide")
st.title("🎭 Rituals & Storytelling — The Temple of Meaning")

st.markdown("Define trade archetypes and assign meaning to journal entries.")

archetypes = {
    "Trade of Courage": "Loss but disciplined exit",
    "Trade of Wisdom": "Small win, avoided greed",
    "Trade of Mastery": "High R-multiple",
    "Trade of Patience": "No trade taken",
    "Lesson of the Day": "Any reflection"
}

for name, meaning in archetypes.items():
    st.markdown(f"**🪄 {name}** — {meaning}")

# import streamlit as st

# st.set_page_config(page_title="Rituals & Storytelling", layout="wide")
# st.title("🎭 Rituals & Storytelling — The Temple of Meaning")

# st.markdown("Design ceremonies, overlays, and mythic narratives for student engagement.")
