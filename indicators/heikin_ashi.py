import pandas as pd #noqa

def compute_heikin_ashi(df):
    df['Ha_close'] = (df['Open'] + df['High'] + df['Low'] + df['Close']) / 4

    df['Ha_open'] = (df['Open'] + df['Close']) / 2
    df['Ha_open'] = df['Ha_open'].shift(1).fillna(df['Ha_open'])

    df['Ha_high'] = df[['High', 'Ha_open', 'Ha_close']].max(axis=1)
    df['Ha_low'] = df[['Low', 'Ha_open', 'Ha_close']].min(axis=1)

    return df
