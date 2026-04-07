import panda as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.metrics import mean_squared_error
from math import sqrt

# -----------------------------
# Generate synthetic demand data
# -----------------------------

np.random.seed(42)

days = 180  # 6 months of data
dates = pd.date_range(start="2025-01-01", periods=days)

# Base demand + seasonality + noise
base_demand = 20
seasonal_pattern = 5 * np.sin(np.linspace(0, 3 * np.pi, days))
noise = np.random.normal(0, 3, days)

demand = base_demand + seasonal_pattern + noise
demand = np.maximum(demand, 0)  # no negative demand

df = pd.DataFrame({
    "date": dates,
    "demand": demand
})

df.set_index("date", inplace=True)

# -----------------------------
# Train-test split
# -----------------------------

train_size = int(len(df) * 0.8)
train = df.iloc[:train_size]
test = df.iloc[train_size:]

# -----------------------------
# Simple moving average model
# -----------------------------

window = 7
train["prediction"] = train["demand"].rolling(window=window).mean()

last_window = train["demand"].iloc[-window:].values
predictions = []

for _ in range(len(test)):
    pred = np.mean(last_window)
    predictions.append(pred)
    last_window = np.append(last_window[1:], pred)

test["prediction"] = predictions

# -----------------------------
# Evaluation
# -----------------------------

rmse = sqrt(mean_squared_error(test["demand"], test["prediction"]))
print(f"Demand Forecasting RMSE: {rmse:.2f}")

# -----------------------------
# Plot results
# -----------------------------

plt.figure(figsize=(10, 5))
plt.plot(train.index, train["demand"], label="Training Demand")
plt.plot(test.index, test["demand"], label="Actual Demand")
plt.plot(test.index, test["prediction"], label="Predicted Demand")
plt.xlabel("Date")
plt.ylabel("Blood Units Required")
plt.title("Blood Demand Forecasting")
plt.legend()
plt.tight_layout()
plt.show()
