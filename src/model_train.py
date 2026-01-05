import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error

# Load feature data
df = pd.read_csv("data/usd_inr_features.csv")

# Features and target
X = df[["ma_7", "ma_30"]]
y = df["Close"]

# Train-test split (time-series safe split)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, shuffle=False
)

# Train model
model = LinearRegression()
model.fit(X_train, y_train)

# Predictions
y_pred = model.predict(X_test)

# Evaluation
mae = mean_absolute_error(y_test, y_pred)
mse = mean_squared_error(y_test, y_pred)
rmse = mse ** 0.5

print("Model: Linear Regression")
print("MAE:", mae)
print("RMSE:", rmse)

# Save predictions
pred_df = pd.DataFrame({
    "Actual": y_test.values,
    "Predicted": y_pred
})

pred_df.to_csv("data/predictions_linear_regression.csv", index=False)

print("Predictions saved to data/predictions_linear_regression.csv")
