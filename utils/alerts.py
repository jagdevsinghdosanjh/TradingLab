def generate_alert(symbol, exchange, action, qty, product="INTRADAY"):
    return {
        "symbol": symbol,
        "exchange": exchange,
        "transaction_type": action,
        "order_type": "MARKET",
        "quantity": qty,
        "product_type": product,
        "validity": "DAY"
    }