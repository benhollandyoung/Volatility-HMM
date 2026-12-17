# This is the file to import and clean the data
import yfinance as yf
from pathlib import Path
import pandas as pd
import numpy as np

path = Path("../../data/data.csv")

# Download (if not present) from Yfinance for data between dates
if path.exists():
    df = pd.read_csv(path, index_col=0, parse_dates=True) 
else:
    # We don't need multi_level_index and we don't want the adjust prices to use row prices
    df = yf.download("^FTSE", start="2000-01-01", end="2026-08-01", auto_adjust=False, multi_level_index=False)
    if df is None or df.empty:
        raise RuntimeError("DataFrame is empty")
    df.to_csv(path)

# # Remove any rows where close is missing - imputing here not appropriate 
# # Set index to datetime?
# df = df[df["Close"].notna()] - this was one of my initial ones, I quite like it
df = df.dropna(subset="Close") #subset here means we look at the Close column
#
# # Create the log returns from these 
#
close_prices = df["Close"]
log_close_prices = np.log(close_prices)
log_returns = log_close_prices.diff()
log_returns = log_returns.dropna()
#
#
#
# # Split into train-test split 
#
train_returns = log_returns.loc["2000-01-01":"2018-12-31"]
test_returns = log_returns.loc["2019-01-01":"2026-07-31"]




