import pandas as pd
import matplotlib.pyplot as plt

# Load data
features_df = pd.read_csv("data/usd_inr_features.csv")
pred_df = pd.read_csv("data/predictions_linear_regression.csv")

# Convert Date to datetime
features_df["Date"] = pd.to_datetime(features_df["Date"])

# Align dates with predictions (same test size)
dates = features_df["Date"].iloc[-len(pred_df):]

# Plot
plt.figure(figsize=(12, 6))
plt.plot(dates, pred_df["Actual"], label="Actual USD-INR")
plt.plot(dates, pred_df["Predicted"], label="Predicted USD-INR")

plt.title("USD-INR Exchange Rate Prediction (Linear Regression)")
plt.xlabel("Date")
plt.ylabel("Exchange Rate")
plt.legend()
plt.tight_layout()
plt.show()
