# K-Means Clustering - Mall Customers, 5 clusters, Annual Income & Spending Score
# Original Question: 12

import pandas as pd
from pathlib import Path
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

dataset_path = Path(__file__).resolve().parent / "12_kmeans.csv"

print("=== K-Means Clustering - Mall Customers ===")
print("Loading local dataset:", dataset_path.name)
print()

df = pd.read_csv(dataset_path)

print("Dataset Shape:", df.shape)
print("Columns:", list(df.columns))
print()

X = df[['Annual Income (k$)', 'Spending Score (1-100)']]

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

kmeans = KMeans(n_clusters=5, random_state=42, n_init=10)
clusters = kmeans.fit_predict(X_scaled)

df['Cluster'] = clusters

print("Cluster Centers (scaled):")
for i, center in enumerate(kmeans.cluster_centers_):
    print(f"  Cluster {i}: Income={center[0]:.2f}, Spending={center[1]:.2f}")
print()

centers_original = scaler.inverse_transform(kmeans.cluster_centers_)
print("Cluster Centers (original units):")
for i, center in enumerate(centers_original):
    print(f"  Cluster {i}: Income={center[0]:.2f}k$, Spending={center[1]:.2f}")
print()

print("Customer Count per Cluster:")
for i in range(5):
    count = (df['Cluster'] == i).sum()
    print(f"  Cluster {i}: {count} customers")

# ==========================================
# HOW TO RUN THIS PROGRAM
# ==========================================
# Python Version: Python 3.10+
# Install dependencies:
# pip install pandas scikit-learn numpy
#
# Internet Required: No
#
# Run:
# python 12_kmeans.py
# ==========================================
