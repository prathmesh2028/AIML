# Titanic Dataset - Remove duplicates, unnecessary columns, handle missing values, 80:20 split
# Original Question: 7

import pandas as pd
from pathlib import Path
from sklearn.model_selection import train_test_split
import matplotlib.pyplot as plt
import seaborn as sns

dataset_path = Path(__file__).resolve().parent / "07_titanic_preprocessing.csv"

print("=== Titanic Dataset Preprocessing ===")
print("Loading local dataset:", dataset_path.name)
print()

df = pd.read_csv(dataset_path)

print("Original Dataset Shape:", df.shape)
print("Original Columns:", list(df.columns))
print()

df = df.drop_duplicates()
print("After removing duplicates:", df.shape)
print()

columns_to_remove = ['PassengerId', 'Name', 'Ticket', 'Cabin']
df = df.drop(columns=columns_to_remove, errors='ignore')
print("After removing unnecessary columns:", df.shape)
print("Remaining Columns:", list(df.columns))
print()

print("Missing values before handling:")
print(df.isnull().sum())
print()

df['Age'] = df['Age'].fillna(df['Age'].median())
df['Embarked'] = df['Embarked'].fillna(df['Embarked'].mode()[0])
print("Missing values after handling:")
print(df.isnull().sum())
print()

X = df.drop('Survived', axis=1)
y = df['Survived']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

print("Train-Test Split (80:20):")
print(f"Training set size: {X_train.shape[0]}")
print(f"Testing set size: {X_test.shape[0]}")
print()

print("Final Processed Dataset Info:")
print(df.info())

# Graph: target distribution.
plt.figure(figsize=(7, 4))
sns.countplot(data=df, x="Survived", hue="Survived", palette="Set2", legend=False)
plt.xticks([0, 1], ["Did Not Survive", "Survived"])
plt.title("Titanic Survival Distribution")
plt.xlabel("Survival Status")
plt.ylabel("Passenger Count")
plt.tight_layout()
plt.show()

# Graph: missing values remaining after preprocessing.
missing_counts = df.isnull().sum()
plt.figure(figsize=(10, 4))
missing_counts.plot(kind="bar", color="tomato")
plt.title("Missing Values After Preprocessing")
plt.xlabel("Column")
plt.ylabel("Missing Value Count")
plt.xticks(rotation=45, ha="right")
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
# python 07_titanic_preprocessing.py
# ==========================================
