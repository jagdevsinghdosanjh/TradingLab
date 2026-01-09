import pandas as pd

def compute_supertrend(df, atr_period: int = 10, multiplier: float = 3.0):
    hl2 = (df['High'] + df['Low']) / 2

    df['TR'] = (
        (df['High'] - df['Low']).abs()
        .combine((df['High'] - df['Close'].shift()).abs(), max)
        .combine((df['Low'] - df['Close'].shift()).abs(), max)
    )

    df['ATR'] = df['TR'].rolling(atr_period).mean()

    df['UpperBand'] = hl2 + multiplier * df['ATR']
    df['LowerBand'] = hl2 - multiplier * df['ATR']

    df['Supertrend'] = df['UpperBand']
    df['Trend'] = 1

    for i in range(1, len(df)):
        if df['Close'].iloc[i] > df['Supertrend'].iloc[i - 1]:
            df.at[df.index[i], 'Supertrend'] = df['LowerBand'].iloc[i]
            df.at[df.index[i], 'Trend'] = 1
        else:
            df.at[df.index[i], 'Supertrend'] = df['UpperBand'].iloc[i]
            df.at[df.index[i], 'Trend'] = -1

    return df
