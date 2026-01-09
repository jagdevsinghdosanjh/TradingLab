# 🔥 TradingLab – Heikin‑Ashi + Supertrend Trading Dashboard

A mythic fusion of clarity, trend logic, and emotional intelligence.

TradingLab is a modular, Streamlit‑powered trading analytics dashboard designed to help traders visualize market structure, analyze trends, and backtest simple rule‑based strategies using Heikin‑Ashi candles and the Supertrend indicator.

Built with a clean architecture and educator‑friendly design, TradingLab is ideal for:

Students learning technical analysis

Traders exploring trend‑following systems

Educators demonstrating market structure

Developers building modular trading tools

Anyone who wants a beautiful, interactive trading dashboard

TradingLab blends technical precision with a poetic, mythic interface — turning market analysis into a ritual of clarity and insight.

✨ Features
📊 Heikin‑Ashi Candlestick Chart
Smooths price action to reveal trend direction with clarity.

⚡ Supertrend Indicator
Dynamic trend‑following overlay with adjustable ATR period and multiplier.

🎛 Strategy Control Panel
Interactive sidebar with sliders for:

ATR Period

Supertrend Multiplier

Risk % per Trade

Symbol selection (US + NSE tickers)

🧪 Backtesting Engine
Simple rule‑based backtest using:

Trend flips

HA candle confirmation

Equity tracking

Trade count

🔔 JSON Alert Generator
Creates clean, ready‑to‑use JSON alerts for webhook‑based automation.

🎨 Modular UI Components
Header and footer extracted into utils/ui_components.py for clean architecture.

🧱 Clean, Modular Codebase
utils/data_loader.py

indicators/heikin_ashi.py

indicators/supertrend.py

utils/backtest.py

utils/alerts.py

utils/ui_components.py

app.py

## 🚀 Installation

1. Clone the repository

[TRADINGLAB Repository](https://github.com/jagdevsinghdosanjh/TRADINGLAB.git)
cd TRADINGLAB

cd tradinglab

2.Create a virtual environment

bash python -m venv .venv

3.Activate the environment

Windows:

bash
.venv\Scripts\activate
macOS/Linux:

bash
source .venv/bin/activate
4. Install dependencies
bash
pip install -r requirements.txt
5. Run the app
bash
streamlit run app.py
🧩 Project Structure
Code
TRADINGLAB/
│
├── app.py
├── requirements.txt
├── README.md
│
├── utils/
│   ├── data_loader.py
│   ├── backtest.py
│   ├── alerts.py
│   ├── ui_components.py
│
└── indicators/
    ├── heikin_ashi.py
    └── supertrend.py
🖼️ Screenshots
(Add your screenshots here)

Code
![TradingLab Dashboard](screenshots/dashboard.png)
🛣️ Roadmap
Multi‑timeframe analysis

Trend Strength Meter

Volume Profile

Dhan Webhook Integration

Tabbed layout (Chart / Backtest / Alerts / Settings)

Strategy presets

Live data mode

Portfolio view

🤝 Contributing
Pull requests are welcome.
For major changes, please open an issue first to discuss what you’d like to modify.

📄 License
MIT License (or whichever you choose)

❤️ Acknowledgements
TradingLab is built with:

Streamlit

Plotly

Pandas

yfinance

And powered by your mythic vision of clarity, ritual, and precision.
