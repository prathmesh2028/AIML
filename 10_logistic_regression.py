# Logistic Regression - Breast Cancer Dataset, preprocessing, metrics
# Original Question: 10

import pandas as pd
from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix
import matplotlib.pyplot as plt
import seaborn as sns

print("=== Logistic Regression - Breast Cancer ===")
print()

dataset_path = Path(__file__).resolve().parent / "10_logistic_regression.csv"
df = pd.read_csv(dataset_path)

# Convert the diagnosis labels from M/B to malignant/benign (1/0).
df["target"] = df["diagnosis"].map({"M": 1, "B": 0})
X = df.drop(columns=["id", "diagnosis", "target"])
y = df["target"]

print("Dataset Shape:", X.shape)
print("Classes:", ["malignant", "benign"])
print()

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

model = LogisticRegression(max_iter=1000, random_state=42)
model.fit(X_train_scaled, y_train)

y_pred = model.predict(X_test_scaled)

accuracy = accuracy_score(y_test, y_pred)
precision = precision_score(y_test, y_pred)
recall = recall_score(y_test, y_pred)
f1 = f1_score(y_test, y_pred)
cm = confusion_matrix(y_test, y_pred)

print("Model Evaluation Metrics:")
print(f"Accuracy: {accuracy:.4f}")
print(f"Precision: {precision:.4f}")
print(f"Recall: {recall:.4f}")
print(f"F1-Score: {f1:.4f}")
print()
print("Confusion Matrix:")
print(cm)

# Heatmap: logistic regression confusion matrix.
plt.figure(figsize=(6, 5))
sns.heatmap(cm, annot=True, fmt="d", cmap="Greens",
            xticklabels=["Benign", "Malignant"],
            yticklabels=["Benign", "Malignant"])
plt.title("Logistic Regression Confusion Matrix")
plt.xlabel("Predicted Label")
plt.ylabel("Actual Label")
plt.tight_layout()
plt.show()

# ==========================================
# HOW TO RUN THIS PROGRAM
# ==========================================
# Python Version: Python 3.10+
# Install dependencies:
# pip install scikit-learn numpy
#
# Run:
# python 10_logistic_regression.py
# ==========================================
