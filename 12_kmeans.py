# K-Means Clustering - Mall Customers, 5 clusters, Annual Income & Spending Score
# Original Question: 12

import pandas as pd
from pathlib import Path
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt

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

# Elbow method graph.
inertia = []
k_values = range(1, 11)
for k in k_values:
    model = KMeans(n_clusters=k, random_state=42, n_init=10)
    model.fit(X_scaled)
    inertia.append(model.inertia_)

plt.figure(figsize=(7, 5))
plt.plot(k_values, inertia, marker="o", color="purple")
plt.title("K-Means Elbow Method")
plt.xlabel("Number of Clusters (K)")
plt.ylabel("Inertia")
plt.xticks(k_values)
plt.tight_layout()
plt.show()

# Scatter plot of customer clusters.
plt.figure(figsize=(8, 6))
scatter = plt.scatter(df["Annual Income (k$)"], df["Spending Score (1-100)"],
                      c=df["Cluster"], cmap="viridis", s=50)
plt.scatter(centers_original[:, 0], centers_original[:, 1],
            c="red", marker="X", s=220, edgecolor="black", label="Centroids")
plt.title("K-Means Customer Segments")
plt.xlabel("Annual Income (k$)")
plt.ylabel("Spending Score (1-100)")
plt.legend()
plt.colorbar(scatter, label="Cluster")
plt.tight_layout()
plt.show()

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
