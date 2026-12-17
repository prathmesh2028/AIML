# Greedy Best First Search - Find path from A to G using heuristics
# Original Question: 5

import heapq
import matplotlib.pyplot as plt
import networkx as nx

graph = {
    'A': [('B', 1), ('C', 4)],
    'B': [('D', 2), ('E', 5)],
    'C': [('F', 1)],
    'D': [],
    'E': [('G', 2)],
    'F': [('G', 3)],
    'G': []
}

heuristic = {
    'A': 7,
    'B': 6,
    'C': 4,
    'D': 5,
    'E': 3,
    'F': 2,
    'G': 0
}

def greedy_best_first(start, goal):
    priority_queue = [(heuristic[start], 0, [start])]
    visited = set()

    while priority_queue:
        h, cost, path = heapq.heappop(priority_queue)
        node = path[-1]

        if node == goal:
            return path, cost

        if node not in visited:
            visited.add(node)

            for neighbor, edge_cost in graph[node]:
                if neighbor not in visited:
                    new_cost = cost + edge_cost
                    new_path = path + [neighbor]
                    heapq.heappush(priority_queue, (heuristic[neighbor], new_cost, new_path))

    return None, 0

print("=== Greedy Best First Search ===")
print("Graph:", graph)
print("Heuristics:", heuristic)
print()

start = 'A'
goal = 'G'

path, total_cost = greedy_best_first(start, goal)

print(f"Start Node: {start}")
print(f"Goal Node: {goal}")
print(f"Path: {' -> '.join(path)}")
print(f"Total Path Length: {total_cost}")

# Plot graph and heuristic values.
G = nx.DiGraph()
for node, neighbors in graph.items():
    G.add_node(node)
    G.add_edges_from((node, neighbor) for neighbor, _ in neighbors)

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
for node, (x, y) in pos.items():
    plt.text(x, y - 0.28, f"h={heuristic[node]}",
             ha="center", fontsize=9)
plt.title("Greedy Best-First Search Graph")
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
# python 05_greedy_best_first.py
# ==========================================
