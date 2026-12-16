# Breadth First Search - Find path from A to G
# Original Question: 3

from collections import deque

graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': ['G'],
    'F': ['G'],
    'G': []
}

def bfs(start, goal):
    queue = deque([[start]])
    visited = set()
    explored = []

    while queue:
        path = queue.popleft()
        node = path[-1]

        if node == goal:
            return path, len(path) - 1, explored

        if node not in visited:
            visited.add(node)
            explored.append(node)

            for neighbor in graph[node]:
                if neighbor not in visited:
                    new_path = path + [neighbor]
                    queue.append(new_path)

    return None, 0, explored

print("=== Breadth First Search ===")
print("Graph:", graph)
print()

start = 'A'
goal = 'G'

path, path_length, explored = bfs(start, goal)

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
# python 03_bfs.py
# ==========================================
