# Breadth First Search - Find path from A to G
# Original Question: 3

from collections import deque
import matplotlib.pyplot as plt
import networkx as nx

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

# Plot the graph and highlight the BFS path.
G = nx.DiGraph()
for node, neighbors in graph.items():
    G.add_node(node)
    G.add_edges_from((node, neighbor) for neighbor in neighbors)

pos = {
    'A': (0, 2), 'B': (1, 3), 'C': (1, 1),
    'D': (2, 4), 'E': (2, 3), 'F': (2, 1), 'G': (3, 2)
}
path_edges = list(zip(path, path[1:]))

plt.figure(figsize=(9, 5))
nx.draw(G, pos, with_labels=True, node_color="lightblue",
        node_size=1000, font_weight="bold", arrows=True)
nx.draw_networkx_nodes(G, pos, nodelist=path, node_color="orange", node_size=1000)
nx.draw_networkx_edges(G, pos, edgelist=path_edges, edge_color="red",
                       width=3, arrows=True)
plt.title("BFS Search Graph (Start=A, Goal=G)")
plt.axis("off")
plt.tight_layout()
plt.show()

# ==========================================
# HOW TO RUN THIS PROGRAM
# ==========================================
# Python Version: Python 3.10+
# Install dependencies: None (uses only built-in Python)
#
# Run:
# python 03_bfs.py
# ==========================================
