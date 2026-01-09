import yfinance as yf
import pandas as pd
from pandas import DataFrame
import logging

def load_price_data(ticker: str, period="6mo", interval="1d") -> DataFrame | None:
    logging.basicConfig(level=logging.INFO)

    # Download data
    try:
        df = yf.download(ticker, period=period, interval=interval)
    except Exception as e:
        logging.error(f"Error downloading {ticker}: {e}")
        return None

    # Validate
    if df is None or df.empty:
        logging.warning(f"No data returned for {ticker}")
        return None

    logging.info(f"Downloaded {len(df)} rows for {ticker}")
    print("Raw columns:", df.columns.tolist())

    # Flatten MultiIndex columns
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = ['_'.join(col).strip() for col in df.columns]

    # Normalize to lowercase
    df.columns = [str(c).lower().strip() for c in df.columns]

    # Smart renaming
    rename_map = {}
    for col in df.columns:
        if "open" in col:
            rename_map[col] = "Open"
        elif "high" in col:
            rename_map[col] = "High"
        elif "low" in col:
            rename_map[col] = "Low"
        elif "close" in col and "adj" not in col:
            rename_map[col] = "Close"
        elif "adj" in col and "close" in col:
            rename_map[col] = "Adj Close"
        elif "volume" in col:
            rename_map[col] = "Volume"

    df.rename(columns=rename_map, inplace=True)
    print("Final columns:", df.columns.tolist())

    # Ensure required columns exist
    required = ["Open", "High", "Low", "Close"]
    for col in required:
        if col not in df.columns:
            logging.error(f"Missing required column: {col}")
            return None

    return df
