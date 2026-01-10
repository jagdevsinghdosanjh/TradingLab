# core/utils.py

import datetime

def format_currency(value):
    return f"₹{value:,.2f}"

def format_datetime(ts=None):
    if not ts:
        ts = datetime.datetime.now()
    return ts.strftime("%d-%b-%Y %H:%M")

def generate_trade_id(symbol):
    timestamp = datetime.datetime.now().strftime("%Y%m%d%H%M%S")
    return f"{symbol}_{timestamp}"
