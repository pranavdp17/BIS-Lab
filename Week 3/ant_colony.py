import random
import networkx as nx
import matplotlib.pyplot as plt
distance = [
    [0, 2, 4, 5],
    [2, 0, 1, 3],
    [4, 1, 0, 2],
    [5, 3, 2, 0]
]
pheromone = [[1.0 if i != j else 0.0 for j in range(4)]
             for i in range(4)]
best_route = None
best_distance = float('inf')
for iteration in range(20):
    for ant in range(5):
        route = [0]
        current = 0
        while current != 3:
            choices = [i for i in range(4)
                       if i not in route and distance[current][i] > 0]
            weights = [pheromone[current][i] / distance[current][i]
                       for i in choices]
            next_node = random.choices(choices, weights=weights)[0]
            route.append(next_node)
            current = next_node
        total = sum(distance[route[i]][route[i + 1]]
                    for i in range(len(route) - 1))
        if total < best_distance:
            best_distance = total
            best_route = route
        for i in range(len(route) - 1):
            a, b = route[i], route[i + 1]
            pheromone[a][b] += 1 / total
            pheromone[b][a] += 1 / total
    for i in range(4):
        for j in range(4):
            pheromone[i][j] *= 0.8
print("Best route:", best_route)
print("Total distance:", best_distance)
G = nx.Graph()
for i in range(4):
    for j in range(i + 1, 4):
        G.add_edge(i, j, weight=distance[i][j])
pos = nx.spring_layout(G, seed=1)
nx.draw(G, pos, with_labels=True, node_color="lightblue",
        node_size=1500, font_size=12)
labels = nx.get_edge_attributes(G, 'weight')
nx.draw_networkx_edge_labels(G, pos, edge_labels=labels)
best_edges = list(zip(best_route, best_route[1:]))
nx.draw_networkx_edges(G, pos, edgelist=best_edges,
                       edge_color="red", width=3)
plt.title("ACO Routing - Best Network Path")
plt.show()