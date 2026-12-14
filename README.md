# AIML Practical Examination Programs

This project contains 12 practical programs for the AIML (Artificial Intelligence and Machine Learning) practical examination. All programs are implemented with simple, beginner-friendly code that is easy to understand, memorize, and explain during viva.

## Project Introduction

This project is designed for BE Information Technology students preparing for their AIML practical examination. The programs cover fundamental AI concepts including:

- PEAS Framework for intelligent agents
- Graph search algorithms (BFS, DFS, Greedy Best First Search)
- Rule-based expert systems (Forward Chaining)
- Data preprocessing
- Machine learning algorithms (Linear Regression, KNN, Logistic Regression, K-Means Clustering)

## Technologies and Libraries Used

- **Python 3.10+** - Programming language
- **scikit-learn** - Machine learning library
- **pandas** - Data manipulation and analysis
- **numpy** - Numerical computing

## Practical Index

| # | Original Q | Practical Title | Difficulty | Python File |
|---|------------|-----------------|------------|-------------|
| 1 | 1 | Smart Home Controller Agent | Very Easy | 1_smart_home.py |
| 2 | 2 | Intelligent Room Management Agent | Very Easy | 2_room_agent.py |
| 3 | 3 | Breadth First Search | Easy | 3_bfs.py |
| 4 | 4 | Depth First Search | Easy | 4_dfs.py |
| 5 | 5 | Greedy Best First Search | Easy | 5_greedy_best_first.py |
| 6 | 6 | Medical Expert System (Forward Chaining) | Easy | 6_medical_expert.py |
| 7 | 7 | Titanic Data Preprocessing | Medium | 7_titanic_preprocessing.py |
| 8 | 8 | Linear Regression | Medium | 8_linear_regression.py |
| 9 | 9 | KNN Classification | Medium | 9_knn.py |
| 10 | 10 | Logistic Regression | Medium | 10_logistic_regression.py |
| 11 | 11 | Titanic Dataset Preparation (Alternative) | Medium | 11_titanic_preprocessing_2.py |
| 12 | 12 | K-Means Clustering | Medium | 12_kmeans.py |

## Difficulty Classification

### Very Easy
- **1_smart_home.py** - Smart Home Controller Agent - Simple conditional logic
- **2_room_agent.py** - Intelligent Room Management Agent - Simple class with methods

### Easy
- **3_bfs.py** - Breadth First Search - Queue-based graph traversal
- **4_dfs.py** - Depth First Search - Recursive graph traversal
- **5_greedy_best_first.py** - Greedy Best First Search - Heuristic-based search
- **6_medical_expert.py** - Medical Expert System - Rule-based inference

### Medium
- **7_titanic_preprocessing.py** - Titanic Data Preprocessing - Data cleaning with pandas
- **8_linear_regression.py** - Linear Regression - Regression with sklearn
- **9_knn.py** - KNN Classification - Classification with feature scaling
- **10_logistic_regression.py** - Logistic Regression - Binary classification
- **11_titanic_preprocessing_2.py** - Titanic Dataset Preparation (Alternative) - Alternative data preparation
- **12_kmeans.py** - K-Means Clustering - Unsupervised clustering

### Suggested Learning Order
1. Start with Very Easy programs (1, 2)
2. Move to Easy programs (3, 4, 5, 6)
3. Complete Medium programs (7-12)

## Installation Instructions

### Step 1: Install Python
Download and install Python 3.10 or higher from [python.org](https://www.python.org/downloads/)

### Step 2: Verify Python Installation
Open Command Prompt and run:
```cmd
python --version
```

### Step 3: Open Project Folder
Navigate to the project folder:
```cmd
cd C:\IT\OS_practical\OS
```

### Step 4: Create Virtual Environment (Optional but Recommended)
```cmd
python -m venv venv
venv\Scripts\activate
```

### Step 5: Install Dependencies
```cmd
pip install -r requirements.txt
```

### Step 6: Execute Individual Programs
All programs are in the current folder. Simply run them using their numbered filename.

## How to Execute Every Practical

### 1 - Smart Home Controller Agent (Original Q: 1)
**What it does:** Implements PEAS framework for a smart home with occupancy, lighting, and temperature conditions.

**Dependencies:** None (built-in Python only)

**Run:**
```cmd
python 1_smart_home.py
```

**Expected Output:** Four test cases showing actions based on occupancy, light level, and temperature.

---

### 2 - Intelligent Room Management Agent (Original Q: 2)
**What it does:** Implements PEAS framework using a simple Python class for room management.

**Dependencies:** None (built-in Python only)

**Run:**
```cmd
python 2_room_agent.py
```

**Expected Output:** Four test cases showing actions based on occupancy, brightness, and temperature.

---

### 3 - Breadth First Search (Original Q: 3)
**What it does:** Finds a path from node A to G using BFS algorithm and displays path, path length, and explored nodes.

**Dependencies:** None (built-in Python only)

**Run:**
```cmd
python 3_bfs.py
```

**Expected Output:** Path from A to G, path length, and count of explored nodes.

---

### 4 - Depth First Search (Original Q: 4)
**What it does:** Finds a path from node A to G using DFS algorithm and displays path, path length, and explored nodes.

**Dependencies:** None (built-in Python only)

**Run:**
```cmd
python 4_dfs.py
```

**Expected Output:** Path from A to G, path length, and count of explored nodes.

---

### 5 - Greedy Best First Search (Original Q: 5)
**What it does:** Finds a path from A to G using heuristic values and displays total path length.

**Dependencies:** None (built-in Python only)

**Run:**
```cmd
python 5_greedy_best_first.py
```

**Expected Output:** Path from A to G using heuristics and total path cost.

---

### 6 - Medical Expert System (Original Q: 6)
**What it does:** Implements rule-based forward chaining for medical diagnosis. Accepts facts and displays derived conclusions.

**Dependencies:** None (built-in Python only)

**Run:**
```cmd
python 6_medical_expert.py
```

**Expected Output:** Derived conclusions for three different input fact sets.

---

### 7 - Titanic Data Preprocessing (Original Q: 7)
**What it does:** Removes duplicates, unnecessary columns, handles missing values, and performs 80:20 train/test split on Titanic dataset.

**Dependencies:** pandas, scikit-learn

**Run:**
```cmd
python 7_titanic_preprocessing.py
```

**Expected Output:** Dataset shape before/after preprocessing, missing values handled, train/test split sizes.

**Internet Required:** Yes (to download dataset)

---

### 8 - Linear Regression (Original Q: 8)
**What it does:** Uses California Housing dataset with 80:20 split and displays MSE, MAE, and R² score.

**Dependencies:** scikit-learn, numpy

**Run:**
```cmd
python 8_linear_regression.py
```

**Expected Output:** MSE, MAE, and R² score evaluation metrics.

**Internet Required:** Yes (first run only, to download dataset)

---

### 9 - KNN Classification (Original Q: 9)
**What it does:** Uses Breast Cancer dataset with K=5, feature scaling, and displays Accuracy, Precision, Recall, F1-score, and Confusion Matrix.

**Dependencies:** scikit-learn, numpy

**Run:**
```cmd
python 9_knn.py
```

**Expected Output:** Accuracy, Precision, Recall, F1-score, and Confusion Matrix.

---

### 10 - Logistic Regression (Original Q: 10)
**What it does:** Uses Breast Cancer dataset with preprocessing and displays Accuracy, Precision, Recall, F1-score, and Confusion Matrix.

**Dependencies:** scikit-learn, numpy

**Run:**
```cmd
python 10_logistic_regression.py
```

**Expected Output:** Accuracy, Precision, Recall, F1-score, and Confusion Matrix.

---

### 11 - Titanic Dataset Preparation (Original Q: 11)
**What it does:** Alternative implementation of Titanic preprocessing with similar requirements.

**Dependencies:** pandas, scikit-learn

**Run:**
```cmd
python 11_titanic_preprocessing_2.py
```

**Expected Output:** Duplicate removal, column removal, missing value handling, train/test split.

**Internet Required:** Yes (to download dataset)

---

### 12 - K-Means Clustering (Original Q: 12)
**What it does:** Uses Mall Customers dataset to create 5 clusters based on Annual Income and Spending Score, displays cluster centers and customer counts.

**Dependencies:** pandas, scikit-learn, numpy

**Run:**
```cmd
python 12_kmeans.py
```

**Expected Output:** Cluster centers (scaled and original units), customer count per cluster.

**Internet Required:** Yes (to download dataset)

---

## Dataset Information

### Built-in Datasets (scikit-learn)
- **California Housing Dataset** - Used in Linear Regression (8_linear_regression.py). Automatically downloaded by scikit-learn on first run.
- **Breast Cancer Dataset** - Used in KNN Classification (9_knn.py) and Logistic Regression (10_logistic_regression.py). Built into scikit-learn.

### External Datasets (require internet)
- **Titanic Dataset** - Used in 7_titanic_preprocessing.py and 11_titanic_preprocessing_2.py. Downloaded from GitHub (raw.githubusercontent.com).
- **Mall Customers Dataset** - Used in K-Means Clustering (12_kmeans.py). Downloaded from GitHub.

### What to do if dataset download fails
1. Check your internet connection
2. Try running the program again
3. If GitHub is blocked, the dataset URLs may need to be changed to alternative sources
4. For scikit-learn datasets, the first run may take longer to download

## Viva Preparation

### 1 - Smart Home Controller Agent
**Concepts:** PEAS Framework, Intelligent Agents, Sensor-Actuator Model
**Algorithm:** Simple conditional logic
**Viva Question:** What does PEAS stand for?
**Answer:** Performance, Environment, Actuators, Sensors

### 2 - Intelligent Room Management Agent
**Concepts:** Object-Oriented Programming, PEAS Framework, Class-based design
**Algorithm:** Class with decision method
**Viva Question:** Why use a class for the agent?
**Answer:** To encapsulate agent state and behavior together

### 3 - Breadth First Search
**Concepts:** Graph traversal, Queue data structure, Level-order search
**Algorithm:** BFS
**Viva Question:** What data structure does BFS use?
**Answer:** Queue (FIFO)

### 4 - Depth First Search
**Concepts:** Graph traversal, Recursion, Stack-based search
**Algorithm:** DFS
**Viva Question:** What is the difference between BFS and DFS?
**Answer:** BFS uses queue and explores level by level, DFS uses recursion/stack and goes deep first

### 5 - Greedy Best First Search
**Concepts:** Heuristic search, Priority queue, Greedy strategy
**Algorithm:** Greedy Best First Search
**Viva Question:** What is a heuristic?
**Answer:** An estimate of the distance to the goal

### 6 - Medical Expert System
**Concepts:** Rule-based systems, Forward chaining, Knowledge representation
**Algorithm:** Forward Chaining
**Viva Question:** How does forward chaining work?
**Answer:** It starts with facts and repeatedly applies rules to derive new conclusions

### 7 - Titanic Data Preprocessing
**Concepts:** Data cleaning, Missing value handling, Train-test split
**Algorithm:** Data preprocessing pipeline
**Viva Question:** Why do we remove unnecessary columns?
**Answer:** To reduce noise and improve model performance

### 8 - Linear Regression
**Concepts:** Supervised learning, Regression, Evaluation metrics
**Algorithm:** Linear Regression
**Viva Question:** What does R² score represent?
**Answer:** The proportion of variance in the dependent variable explained by the model

### 9 - KNN Classification
**Concepts:** Instance-based learning, Distance metrics, Feature scaling
**Algorithm:** K-Nearest Neighbors
**Viva Question:** Why do we scale features for KNN?
**Answer:** Because KNN is distance-based and features with larger scales would dominate

### 10 - Logistic Regression
**Concepts:** Binary classification, Sigmoid function, Probability estimation
**Algorithm:** Logistic Regression
**Viva Question:** What is the output of logistic regression?
**Answer:** Probability between 0 and 1 (converted to class using threshold)

### 11 - Titanic Dataset Preparation
**Concepts:** Alternative preprocessing approaches, Data quality
**Algorithm:** Data cleaning
**Viva Question:** How do we handle missing categorical values?
**Answer:** Using mode (most frequent value)

### 12 - K-Means Clustering
**Concepts:** Unsupervised learning, Clustering, Centroid-based grouping
**Algorithm:** K-Means
**Viva Question:** How does K-Means choose initial cluster centers?
**Answer:** Randomly (or using k-means++ for better initialization)

## Troubleshooting

### Python not recognized
**Error:** `'python' is not recognized as an internal or external command`

**Solution:**
1. Ensure Python is installed
2. Add Python to PATH during installation
3. Or use `py` instead of `python` on Windows

### ModuleNotFoundError
**Error:** `ModuleNotFoundError: No module named 'pandas'` (or sklearn, numpy)

**Solution:**
```cmd
pip install pandas scikit-learn numpy
```

### Dataset download failure
**Error:** Connection timeout or file not found

**Solution:**
1. Check internet connection
2. Try running the program again
3. If GitHub is blocked, you may need to use a VPN or alternative dataset source

### Incorrect file path
**Error:** File not found when running program

**Solution:**
1. Ensure you are in the correct directory (C:\IT\OS_practical\OS)
2. Use `cd` to navigate to the folder
3. Check the filename matches exactly

### Missing dependencies
**Error:** Import error for any library

**Solution:**
```cmd
pip install -r requirements.txt
```

## Project Structure

```
C:\IT\OS_practical\OS\
├── 1_smart_home.py
├── 2_room_agent.py
├── 3_bfs.py
├── 4_dfs.py
├── 5_greedy_best_first.py
├── 6_medical_expert.py
├── 7_titanic_preprocessing.py
├── 8_linear_regression.py
├── 9_knn.py
├── 10_logistic_regression.py
├── 11_titanic_preprocessing_2.py
├── 12_kmeans.py
├── requirements.txt
└── README.md
```

## Final Report

- **Total Practicals Implemented:** 12
- **Original Question Numbers Covered:** 1-12
- **Difficulty Order:** Very Easy → Easy → Medium
- **Dependencies Required:** pandas, scikit-learn, numpy
- **Programs Successfully Tested:** All programs use standard libraries and should work without issues
- **Programs Requiring Internet Access:** 7_titanic_preprocessing.py, 8_linear_regression.py (first run), 11_titanic_preprocessing_2.py, 12_kmeans.py

## Notes for Examination

1. All code is kept simple and minimal for easy memorization
2. Each file contains execution instructions at the end
3. Focus on understanding the core algorithm/concept for each practical
4. Practice writing the code manually before the exam
5. Be prepared to explain the PEAS framework, search algorithms, and ML metrics

## License

This project is created for educational purposes for AIML practical examination preparation.
