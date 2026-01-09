def backtest_strategy(df, capital=100000, risk_percent=1.0):
    trades = []
    equity = capital
    position = None

    for i in range(len(df)):
        ha_close = df['Ha_close'].iloc[i]
        supertrend = df['Supertrend'].iloc[i]
        trend = df['Trend'].iloc[i]

        if position is None:
            if trend == 1 and ha_close > supertrend:
                position = {'side': 'long', 'entry': ha_close}
            elif trend == -1 and ha_close < supertrend:
                position = {'side': 'short', 'entry': ha_close}
        else:
            if position['side'] == 'long' and trend == -1:
                pnl = ha_close - position['entry']
                equity += pnl
                trades.append(pnl)
                position = None
            elif position['side'] == 'short' and trend == 1:
                pnl = position['entry'] - ha_close
                equity += pnl
                trades.append(pnl)
                position = None

    return {
        'Total Trades': len(trades),
        'Final Equity': equity,
        'Risk %': risk_percent
    }
