# Linear Regression - California Housing Dataset, 80:20 split, MSE, MAE, R2
# Original Question: 8

import pandas as pd
from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score

print("=== Linear Regression - California Housing ===")
print()

dataset_path = Path(__file__).resolve().parent / "08_linear_regression.csv"
df = pd.read_csv(dataset_path)

# The downloaded housing dataset uses these column names.
df = df.fillna(df.median(numeric_only=True))
X = pd.get_dummies(df.drop("median_house_value", axis=1), columns=["ocean_proximity"], dtype=int)
y = df["median_house_value"]

print("Dataset Shape:", X.shape)
print("Features:", list(X.columns))
print()

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

print("Train-Test Split (80:20):")
print(f"Training samples: {X_train.shape[0]}")
print(f"Testing samples: {X_test.shape[0]}")
print()

model = LinearRegression()
model.fit(X_train, y_train)

y_pred = model.predict(X_test)

mse = mean_squared_error(y_test, y_pred)
mae = mean_absolute_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print("Model Evaluation Metrics:")
print(f"Mean Squared Error (MSE): {mse:.4f}")
print(f"Mean Absolute Error (MAE): {mae:.4f}")
print(f"R² Score: {r2:.4f}")

# ==========================================
# HOW TO RUN THIS PROGRAM
# ==========================================
# Python Version: Python 3.10+
# Install dependencies:
# pip install scikit-learn numpy
#
# Internet Required: No
#
# Run:
# python 08_linear_regression.py
# ==========================================
