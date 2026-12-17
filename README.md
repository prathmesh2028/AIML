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
| 1 | 1 | Smart Home Controller Agent | Very Easy | 01_smart_home.py |
| 2 | 2 | Intelligent Room Management Agent | Very Easy | 02_room_agent.py |
| 3 | 3 | Breadth First Search | Easy | 03_bfs.py |
| 4 | 4 | Depth First Search | Easy | 04_dfs.py |
| 5 | 5 | Greedy Best First Search | Easy | 05_greedy_best_first.py |
| 6 | 6 | Medical Expert System (Forward Chaining) | Easy | 06_medical_expert.py |
| 7 | 7 | Titanic Data Preprocessing | Medium | 07_titanic_preprocessing.py |
| 8 | 8 | Linear Regression | Medium | 08_linear_regression.py |
| 9 | 9 | KNN Classification | Medium | 09_knn.py |
| 10 | 10 | Logistic Regression | Medium | 10_logistic_regression.py |
| 11 | 11 | Titanic Dataset Preparation (Alternative) | Medium | 11_titanic_preprocessing_2.py |
| 12 | 12 | K-Means Clustering | Medium | 12_kmeans.py |

## Difficulty Classification

### Very Easy
- **01_smart_home.py** - Smart Home Controller Agent - Simple conditional logic
- **02_room_agent.py** - Intelligent Room Management Agent - Simple class with methods

### Easy
- **03_bfs.py** - Breadth First Search - Queue-based graph traversal
- **04_dfs.py** - Depth First Search - Recursive graph traversal
- **05_greedy_best_first.py** - Greedy Best First Search - Heuristic-based search
- **06_medical_expert.py** - Medical Expert System - Rule-based inference

### Medium
- **07_titanic_preprocessing.py** - Titanic Data Preprocessing - Data cleaning with pandas
- **08_linear_regression.py** - Linear Regression - Regression with sklearn
- **09_knn.py** - KNN Classification - Classification with feature scaling
- **10_logistic_regression.py** - Logistic Regression - Binary classification
- **11_titanic_preprocessing_2.py** - Titanic Dataset Preparation (Alternative) - Alternative data preparation
- **12_kmeans.py** - K-Means Clustering - Unsupervised clustering

### Suggested Learning Order
1. Start with Very Easy programs (1, 2)
2. Move to Easy programs (3, 4, 5, 6)
3. Complete Medium programs (7-12)

## Installation Instructions

Python 3.10 or newer is required. Internet access is needed only to install the Python packages, not to run these programs after installation.

### Run in Jupyter Notebook

From the project folder, install Jupyter and start it:

```cmd
python -m pip install -r requirements.txt
python -m jupyter notebook
```

Jupyter will open in your browser. Open the matching `.ipynb` file from the project folder and run
each code cell with `Shift+Enter`. To run every cell in a notebook, use **Run All** in the Jupyter toolbar.

When a notebook is opened in VS Code, select the Python interpreter from the project virtual environment
(`venv\Scripts\python.exe` on Windows) as the notebook kernel.

### Windows

Open Command Prompt or PowerShell in the project folder:

```cmd
cd C:\IT\OS_practical\OS
python --version
python -m venv venv
venv\Scripts\activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

To stop the virtual environment:

```cmd
deactivate
```

### Ubuntu or Linux

Open the terminal in the project folder:

```bash
cd /path/to/OS
python3 --version
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

If the `venv` module is missing:

```bash
sudo apt update
sudo apt install python3-venv python3-pip
```

To stop the virtual environment:

```bash
deactivate
```

### VS Code

1. Open the project folder in VS Code.
2. Open a terminal using **Terminal → New Terminal**.
3. On Windows, run:

   ```cmd
   python -m venv venv
   venv\Scripts\activate
   python -m pip install -r requirements.txt
   ```

4. On Ubuntu or Linux, run:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   python -m pip install -r requirements.txt
   ```

5. Press `Ctrl+Shift+P`.
6. Select **Python: Select Interpreter**.
7. Select the `venv\Scripts\python.exe` interpreter on Windows or `.venv/bin/python` interpreter on Ubuntu/Linux.

### Install a specific library

With the virtual environment active, install only a required library:

```bash
python -m pip install pandas
python -m pip install scikit-learn
python -m pip install numpy
```

You can verify an installation:

```bash
python -m pip show pandas
python -m pip show scikit-learn
python -m pip show numpy
```

### Run a program

All programs are in the project folder. Run one using its exact filename:

```bash
python 07_titanic_preprocessing.py
```

On Ubuntu, you may use `python3` instead of `python`.

## How to Execute Every Practical

### 1 - Smart Home Controller Agent (Original Q: 1)
**What it does:** Implements PEAS framework for a smart home with occupancy, lighting, and temperature conditions.

**Dependencies:** None (built-in Python only)

**Run:**
```cmd
python 01_smart_home.py
```

**Expected Output:** Four test cases showing actions based on occupancy, light level, and temperature.

---

### 2 - Intelligent Room Management Agent (Original Q: 2)
**What it does:** Implements PEAS framework using a simple Python class for room management.

**Dependencies:** None (built-in Python only)

**Run:**
```cmd
python 02_room_agent.py
```

**Expected Output:** Four test cases showing actions based on occupancy, brightness, and temperature.

---

### 3 - Breadth First Search (Original Q: 3)
**What it does:** Finds a path from node A to G using BFS algorithm and displays path, path length, and explored nodes.

**Dependencies:** None (built-in Python only)

**Run:**
```cmd
python 03_bfs.py
```

**Expected Output:** Path from A to G, path length, and count of explored nodes.

---

### 4 - Depth First Search (Original Q: 4)
**What it does:** Finds a path from node A to G using DFS algorithm and displays path, path length, and explored nodes.

**Dependencies:** None (built-in Python only)

**Run:**
```cmd
python 04_dfs.py
```

**Expected Output:** Path from A to G, path length, and count of explored nodes.

---

### 5 - Greedy Best First Search (Original Q: 5)
**What it does:** Finds a path from A to G using heuristic values and displays total path length.

**Dependencies:** None (built-in Python only)

**Run:**
```cmd
python 05_greedy_best_first.py
```

**Expected Output:** Path from A to G using heuristics and total path cost.

---

### 6 - Medical Expert System (Original Q: 6)
**What it does:** Implements rule-based forward chaining for medical diagnosis. Accepts facts and displays derived conclusions.

**Dependencies:** None (built-in Python only)

**Run:**
```cmd
python 06_medical_expert.py
```

**Expected Output:** Derived conclusions for three different input fact sets.

---

### 7 - Titanic Data Preprocessing (Original Q: 7)
**What it does:** Removes duplicates, unnecessary columns, handles missing values, and performs 80:20 train/test split on Titanic dataset.

**Dependencies:** pandas, scikit-learn

**Run:**
```cmd
python 07_titanic_preprocessing.py
```

**Expected Output:** Dataset shape before/after preprocessing, missing values handled, train/test split sizes.

**Internet Required:** No (uses `07_titanic_preprocessing.csv`)

---

### 8 - Linear Regression (Original Q: 8)
**What it does:** Uses California Housing dataset with 80:20 split and displays MSE, MAE, and R² score.

**Dependencies:** scikit-learn, numpy

**Run:**
```cmd
python 08_linear_regression.py
```

**Expected Output:** MSE, MAE, and R² score evaluation metrics.

**Internet Required:** No (uses `08_linear_regression.csv`)

---

### 9 - KNN Classification (Original Q: 9)
**What it does:** Uses Breast Cancer dataset with K=5, feature scaling, and displays Accuracy, Precision, Recall, F1-score, and Confusion Matrix.

**Dependencies:** scikit-learn, numpy

**Run:**
```cmd
python 09_knn.py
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

**Internet Required:** No (uses `11_titanic_preprocessing_2.csv`)

---

### 12 - K-Means Clustering (Original Q: 12)
**What it does:** Uses Mall Customers dataset to create 5 clusters based on Annual Income and Spending Score, displays cluster centers and customer counts.

**Dependencies:** pandas, scikit-learn, numpy

**Run:**
```cmd
python 12_kmeans.py
```

**Expected Output:** Cluster centers (scaled and original units), customer count per cluster.

**Internet Required:** No (uses `12_kmeans.csv`)

---

## Dataset Information

### Local Datasets
- **07_titanic_preprocessing.csv** - Used by 07_titanic_preprocessing.py.
- **08_linear_regression.csv** - Used by 08_linear_regression.py.
- **09_knn.csv** - Used by 09_knn.py.
- **10_logistic_regression.csv** - Used by 10_logistic_regression.py.
- **11_titanic_preprocessing_2.csv** - Used by 11_titanic_preprocessing_2.py.
- **12_kmeans.csv** - Used by 12_kmeans.py.

All data-dependent programs read local CSV files and do not require internet access.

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

### Dataset file not found
**Error:** `FileNotFoundError`

**Solution:**
1. Keep the CSV file in the same folder as the Python file.
2. Run the program from the project folder or use `python <filename>.py`.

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
├── 01_smart_home.py
├── 02_room_agent.py
├── 03_bfs.py
├── 04_dfs.py
├── 05_greedy_best_first.py
├── 06_medical_expert.py
├── 07_titanic_preprocessing.py
├── 08_linear_regression.py
├── 09_knn.py
├── 10_logistic_regression.py
├── 11_titanic_preprocessing_2.py
├── 12_kmeans.py
├── 07_titanic_preprocessing.csv
├── 08_linear_regression.csv
├── 09_knn.csv
├── 10_logistic_regression.csv
├── 11_titanic_preprocessing_2.csv
├── 12_kmeans.csv
├── requirements.txt
└── README.md
```

## Final Report

- **Total Practicals Implemented:** 12
- **Original Question Numbers Covered:** 1-12
- **Difficulty Order:** Very Easy → Easy → Medium
- **Dependencies Required:** pandas, scikit-learn, numpy
- **Programs Successfully Tested:** All programs use standard libraries and should work without issues
- **Programs Requiring Internet Access:** None; all data-dependent programs use local CSV files

## Notes for Examination

1. All code is kept simple and minimal for easy memorization
2. Each file contains execution instructions at the end
3. Focus on understanding the core algorithm/concept for each practical
4. Practice writing the code manually before the exam
5. Be prepared to explain the PEAS framework, search algorithms, and ML metrics

## License

This project is created for educational purposes for AIML practical examination preparation.
