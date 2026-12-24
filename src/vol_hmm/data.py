# This is the file to import and clean the data
import yfinance as yf
from pathlib import Path
import pandas as pd
import numpy as np


path = Path(__file__).parent.parent.parent / "data" / "data.csv"

START_DATE = "2000-01-01"
END_DATE = "2026-08-01"
SPLIT_DATE = "2018-12-31"
def load_prices(path, start_date, end_date):
    """Download price data into specified path and drop rows with NA in Close column."""

    if path.exists():
        df = pd.read_csv(path, index_col=0, parse_dates=True) 
    else:
        # We don't need multi_level_index and we don't want the adjust prices to use row prices
        df = yf.download("^FTSE", start=start_date, end=end_date, auto_adjust=False, multi_level_index=False)
        if df is None or df.empty:
            raise RuntimeError("DataFrame is empty")
        path.parent.mkdir(parents=True, exist_ok=True)
        df.to_csv(path)

    df = df.dropna(subset="Close") #subset here means we look at the Close column
    return df["Close"]


# Download (if not present) from Yfinance for data between dates
#
# # Create the log returns from these 

def log_returns(close_prices):
    """ Take Close prices and return log returns from it."""
    log_close_prices = np.log(close_prices)
    returns = log_close_prices.diff()
    returns = returns.dropna()
    return returns
#
# # Split into train-test split 
#

def train_test_split(returns, split_date):
    """Split log returns into test, train with a given split date."""
    train_returns = returns[returns.index <= split_date]
    test_returns = returns[returns.index > split_date]
    return (train_returns, test_returns)



# So that these diagnostics only run when data.py run individually
if __name__ == "__main__":
    close_prices = load_prices(path, START_DATE, END_DATE)
    log_returns_data = log_returns(close_prices)
    train_returns, test_returns = train_test_split(log_returns_data, SPLIT_DATE)
    print(f"Train length {len(train_returns)}")
    print(f"Test length {len(test_returns)}")

    print("Train returns head")
    print(train_returns.head())
    print("Test returns head")
    print(test_returns.head())




