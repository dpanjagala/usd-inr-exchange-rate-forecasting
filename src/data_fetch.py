import yfinance as yf
import pandas as pd

# Define the currency pair
ticker = "USDINR=X"

# Download historical data
data = yf.download(
    ticker,
    start="2015-01-01",   # long-term data
    end= None,             # till today
    interval="1d"         # daily data
)

# Reset index to make Date a column
data.reset_index(inplace=True)

# Save to CSV
data.to_csv("data/usd_inr_daily.csv", index=False)

print("USD-INR exchange rate data downloaded successfully!")
print(data.head())
