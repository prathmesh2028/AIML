# AIML Practical Examination Programs

This repository contains 12 beginner-friendly Artificial Intelligence and Machine Learning practical programs for the AIML practical examination.

Each practical is available in two formats:

- A standalone `.py` file
- A Jupyter `.ipynb` notebook with separate executable cells

All notebooks have been tested and can be run with Jupyter Notebook or VS Code.

## Practical Index

| # | Title | Python File | Notebook | Dataset |
|---|---|---|---|---|
| 1 | Smart Home Controller Agent | `01_smart_home.py` | `01_smart_home.ipynb` | None |
| 2 | Intelligent Room Management Agent | `02_room_agent.py` | `02_room_agent.ipynb` | None |
| 3 | Breadth First Search | `03_bfs.py` | `03_bfs.ipynb` | None |
| 4 | Depth First Search | `04_dfs.py` | `04_dfs.ipynb` | None |
| 5 | Greedy Best-First Search | `05_greedy_best_first.py` | `05_greedy_best_first.ipynb` | None |
| 6 | Medical Expert System | `06_medical_expert.py` | `06_medical_expert.ipynb` | None |
| 7 | Titanic Data Preprocessing | `07_titanic_preprocessing.py` | `07_titanic_preprocessing.ipynb` | `07_titanic_preprocessing.csv` |
| 8 | Linear Regression | `08_linear_regression.py` | `08_linear_regression.ipynb` | `08_linear_regression.csv` |
| 9 | KNN Classification | `09_knn.py` | `09_knn.ipynb` | `09_knn.csv` |
| 10 | Logistic Regression | `10_logistic_regression.py` | `10_logistic_regression.ipynb` | `10_logistic_regression.csv` |
| 11 | Alternative Titanic Preprocessing | `11_titanic_preprocessing_2.py` | `11_titanic_preprocessing_2.ipynb` | `11_titanic_preprocessing_2.csv` |
| 12 | K-Means Clustering | `12_kmeans.py` | `12_kmeans.ipynb` | `12_kmeans.csv` |

## Requirements

- Python 3.10 or newer
- pandas
- NumPy
- scikit-learn
- Jupyter Notebook
- matplotlib
- seaborn
- NetworkX

The required packages are listed in `requirements.txt`.

## Setup

Open a terminal in the project folder:

```text
C:\IT\AIML_practical\OS
```

### Windows

```powershell
cd C:\IT\AIML_practical\OS
python -m venv venv
venv\Scripts\activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

To leave the virtual environment:

```powershell
deactivate
```

### Ubuntu or Linux

```bash
cd /path/to/OS
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## Run as Python Files

Run a practical from the project directory:

```powershell
python 03_bfs.py
python 07_titanic_preprocessing.py
python 12_kmeans.py
```

For Linux, replace `python` with `python3` if necessary.

## Run in Jupyter Notebook

Start Jupyter from the project folder:

```powershell
python -m notebook
```

Open the required `.ipynb` file from the browser. Each notebook contains a title and multiple code cells, including:

1. Imports
2. Dataset loading or graph/rule setup
3. Function or model definitions
4. Training or execution
5. Output and evaluation

Run a cell with `Shift+Enter`, or select **Run All** from the Jupyter toolbar.

## Run in VS Code

1. Open the project folder in VS Code.
2. Open a `.ipynb` notebook.
3. Press `Ctrl+Shift+P`.
4. Select **Python: Select Interpreter**.
5. Choose `venv\Scripts\python.exe` on Windows or `.venv/bin/python` on Linux.
6. Select the Python kernel in the notebook toolbar.
7. Use **Run All** or run each cell with `Shift+Enter`.

## Datasets

The project uses local CSV files, so an internet connection is not required to execute the machine learning practicals.

| Practical | CSV File | Source Dataset |
|---|---|---|
| 7 | `07_titanic_preprocessing.csv` | Titanic-Dataset.csv |
| 8 | `08_linear_regression.csv` | housing.csv |
| 9 | `09_knn.csv` | breast-cancer.csv |
| 10 | `10_logistic_regression.csv` | breast-cancer.csv |
| 11 | `11_titanic_preprocessing_2.csv` | Titanic-Dataset.csv |
| 12 | `12_kmeans.csv` | Mall_Customers.csv |

Keep the CSV files in the project directory. The Python and notebook files read them using local relative paths.

## Practical Summary

### 1. Smart Home Controller Agent

Uses PEAS concepts and conditional logic to decide home actions based on occupancy, light level, and temperature.

### 2. Intelligent Room Management Agent

Implements a room agent as a Python class using occupancy, brightness, and temperature conditions.

### 3. Breadth First Search

Uses a queue to find the shortest path from node `A` to node `G` and reports explored nodes.

### 4. Depth First Search

Uses recursion and backtracking to find a path from node `A` to node `G`.

### 5. Greedy Best-First Search

Uses heuristic values and a priority queue to search toward the goal node.

### 6. Medical Expert System

Uses forward chaining to derive medical conclusions from an initial set of facts.

### 7. Titanic Data Preprocessing

Removes duplicate rows and unnecessary columns, fills missing values, and creates an 80:20 train-test split.

### 8. Linear Regression

Uses the housing dataset, encodes the `ocean_proximity` column, creates an 80:20 split, and reports MSE, MAE, and R2 score.

### 9. KNN Classification

Uses breast-cancer measurements, converts `diagnosis` into numeric classes, scales features, and reports KNN metrics with `K=5`.

### 10. Logistic Regression

Uses breast-cancer measurements, converts `diagnosis` into numeric classes, scales features, and reports logistic regression metrics.

### 11. Alternative Titanic Preprocessing

Provides an alternative Titanic cleaning implementation using duplicate removal, column removal, missing-value handling, and an 80:20 split.

### 12. K-Means Clustering

Uses Annual Income and Spending Score to create five scaled clusters and reports cluster centers and customer counts.

## Viva Notes

- **PEAS:** Performance measure, Environment, Actuators, Sensors
- **BFS:** Uses a queue (FIFO) and explores level by level
- **DFS:** Uses recursion or a stack and explores deeply before backtracking
- **Greedy Best-First:** Uses a heuristic to choose the next promising node
- **Forward Chaining:** Starts with known facts and applies rules until no new conclusion is derived
- **Linear Regression:** Predicts continuous values
- **KNN:** Uses neighboring observations and is affected by feature scale
- **Logistic Regression:** Estimates class probabilities
- **K-Means:** An unsupervised clustering algorithm based on centroid distances

## Troubleshooting

### `python` is not recognized

Install Python and enable **Add Python to PATH**, or use `py` instead of `python` on Windows.

### Module not found

Activate the virtual environment and run:

```powershell
python -m pip install -r requirements.txt
```

### Dataset file not found

Make sure the CSV file remains in the project directory and run Jupyter or the Python file from that directory.

### Jupyter server does not start

Install or reinstall Jupyter:

```powershell
python -m pip install jupyter notebook
python -m notebook
```

## License

Created for educational and practical examination preparation.
