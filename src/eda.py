import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.ticker import MaxNLocator

df = pd.read_csv("data/usd_inr_daily.csv", parse_dates=["Date"])
df.set_index("Date", inplace=True)

plt.figure(figsize=(12, 6))
plt.plot(df.index, df["Close"], linewidth=1)

plt.title("USD to INR Exchange Rate (2015–Present)")
plt.xlabel("Year")
plt.ylabel("Exchange Rate (INR)")

# Reduce x-axis clutter
plt.gca().xaxis.set_major_locator(MaxNLocator(10))

plt.tight_layout()
plt.show()
