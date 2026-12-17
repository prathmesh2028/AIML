# Titanic Dataset Preparation - Alternative implementation, remove duplicates, columns, handle missing, 80:20 split
# Original Question: 11

import pandas as pd
from pathlib import Path
from sklearn.model_selection import train_test_split
import matplotlib.pyplot as plt
import seaborn as sns

dataset_path = Path(__file__).resolve().parent / "11_titanic_preprocessing_2.csv"

print("=== Titanic Dataset Preparation (Alternative) ===")
print("Loading local dataset:", dataset_path.name)
print()

df = pd.read_csv(dataset_path)

print("Original dataset:")
print(f"Rows: {df.shape[0]}, Columns: {df.shape[1]}")
print()

initial_rows = df.shape[0]
df = df.drop_duplicates()
removed_duplicates = initial_rows - df.shape[0]
print(f"Removed {removed_duplicates} duplicate rows")
print()

cols_to_drop = ['PassengerId', 'Name', 'Ticket', 'Cabin']
df = df.drop(columns=cols_to_drop, errors='ignore')
print(f"Removed columns: {', '.join(cols_to_drop)}")
print(f"Remaining columns: {', '.join(df.columns)}")
print()

print("Missing values per column:")
for col in df.columns:
    missing = df[col].isnull().sum()
    if missing > 0:
        print(f"  {col}: {missing}")

df['Age'] = df['Age'].fillna(df['Age'].median())
df['Embarked'] = df['Embarked'].fillna(df['Embarked'].mode()[0])
print()
print("Missing values handled with median (Age) and mode (Embarked)")
print()

X = df.drop('Survived', axis=1)
y = df['Survived']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

print("80:20 Train-Test Split:")
print(f"Training: {X_train.shape[0]} samples")
print(f"Testing: {X_test.shape[0]} samples")

# Graph: survival distribution after cleaning.
plt.figure(figsize=(7, 4))
sns.countplot(data=df, x="Survived", hue="Survived", palette="Set2", legend=False)
plt.xticks([0, 1], ["Did Not Survive", "Survived"])
plt.title("Titanic Survival Distribution")
plt.xlabel("Survival Status")
plt.ylabel("Passenger Count")
plt.tight_layout()
plt.show()

# Heatmap: missing values in the processed dataset.
plt.figure(figsize=(12, 5))
sns.heatmap(df.isnull(), cbar=False, cmap="Reds")
plt.title("Missing Values in Processed Titanic Dataset")
plt.xlabel("Columns")
plt.ylabel("Rows")
plt.tight_layout()
plt.show()

# ==========================================
# HOW TO RUN THIS PROGRAM
# ==========================================
# Python Version: Python 3.10+
# Install dependencies:
# pip install pandas scikit-learn
#
# Internet Required: No
#
# Run:
# python 11_titanic_preprocessing_2.py
# ==========================================
