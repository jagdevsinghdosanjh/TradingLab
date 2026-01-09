import streamlit as st

def render_header():
    st.markdown(
        """
        <div style="background-color:#0E1117;padding:20px;border-radius:8px;margin-bottom:20px;">
            <h1 style="color:#4CAF50;text-align:center;margin:0;">
                🔥 TradingLab – Heikin‑Ashi + Supertrend Dashboard
            </h1>
            <p style="color:#CCCCCC;text-align:center;margin-top:8px;">
                A mythic fusion of clarity, trend logic, and emotional intelligence.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

def render_footer():
    st.markdown(
        """
        <hr style="margin-top:40px;margin-bottom:10px;">
        <div style="text-align:center;color:#888888;font-size:14px;">
            Built with ❤️ by Jagdev Singh Dosanjh • Powered by TradingLab Mythic Engine<br>
            <span style="font-size:12px;">Clarity • Ritual • Precision</span>
        </div>
        """,
        unsafe_allow_html=True
    )
