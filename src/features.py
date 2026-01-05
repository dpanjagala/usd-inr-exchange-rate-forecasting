import pandas as pd

# Load data (skip the bad second row)
df = pd.read_csv(
    "data/usd_inr_daily.csv",
    skiprows=[1],          
    parse_dates=["Date"]
)

df.set_index("Date", inplace=True)

# Convert Close column to numeric
df["Close"] = pd.to_numeric(df["Close"], errors="coerce")

# Daily returns
df["return"] = df["Close"].pct_change()

# Lag features
df["lag_1"] = df["Close"].shift(1)
df["lag_7"] = df["Close"].shift(7)
df["lag_30"] = df["Close"].shift(30)

# Moving averages
df["ma_7"] = df["Close"].rolling(7).mean()
df["ma_30"] = df["Close"].rolling(30).mean()

# Drop missing values
df.dropna(inplace=True)

# Save processed data
df.to_csv("data/usd_inr_features.csv")

print("✅ Feature engineering completed!")
print(df.head())
