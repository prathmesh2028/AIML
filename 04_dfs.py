# Depth First Search - Find path from A to G
# Original Question: 4

graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': ['G'],
    'F': ['G'],
    'G': []
}

def dfs(start, goal, visited=None, path=None, explored=None):
    if visited is None:
        visited = set()
    if path is None:
        path = []
    if explored is None:
        explored = []

    visited.add(start)
    explored.append(start)
    path = path + [start]

    if start == goal:
        return path, len(path) - 1, explored

    for neighbor in graph[start]:
        if neighbor not in visited:
            result_path, result_length, result_explored = dfs(neighbor, goal, visited, path, explored)
            if result_path:
                return result_path, result_length, result_explored

    return None, 0, explored

print("=== Depth First Search ===")
print("Graph:", graph)
print()

start = 'A'
goal = 'G'

path, path_length, explored = dfs(start, goal)

print(f"Start Node: {start}")
print(f"Goal Node: {goal}")
print(f"Path: {' -> '.join(path)}")
print(f"Path Length: {path_length}")
print(f"Explored Nodes: {', '.join(explored)}")
print(f"Explored Nodes Count: {len(explored)}")

# ==========================================
# HOW TO RUN THIS PROGRAM
# ==========================================
# Python Version: Python 3.10+
# Install dependencies: None (uses only built-in Python)
#
# Run:
# python 04_dfs.py
# ==========================================
