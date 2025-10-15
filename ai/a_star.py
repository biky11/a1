import heapq
import matplotlib.pyplot as plt
import networkx as nx

def a_star(graph, heuristics, start, goal):

    open_list = []
    heapq.heappush(open_list, (heuristics[start], 0, start, []))  # (f, g, node, path)
    cost_so_far = {start: 0}

    while open_list:
        f, current_cost, current_node, path = heapq.heappop(open_list)

        # If goal is reached, return the path
        if current_node == goal:
            return path + [current_node]

        # Explore neighbors
        for neighbor, cost in graph.get(current_node, {}).items():
            new_cost = current_cost + cost

            # If neighbor not visited or found cheaper path
            if neighbor not in cost_so_far or new_cost < cost_so_far[neighbor]:
                cost_so_far[neighbor] = new_cost
                priority = new_cost + heuristics[neighbor]  # f = g + h
                heapq.heappush(open_list, (priority, new_cost, neighbor, path + [current_node]))

    return None  # No path found

# Graph: distances between cities
graph = {
    'Sibiu': {'Fagaras': 99, 'Rimnicu Vilcea': 80},
    'Rimnicu Vilcea': {'Sibiu': 80, 'Pitesti': 97},
    'Fagaras': {'Sibiu': 99, 'Bucharest': 211},
    'Pitesti': {'Rimnicu Vilcea': 97, 'Bucharest': 101},
    'Bucharest': {'Fagaras': 211, 'Pitesti': 101}
}

# Heuristic values (straight-line distance to Bucharest)
heuristics = {
    'Sibiu': 253,
    'Rimnicu Vilcea': 193,
    'Fagaras': 176,
    'Pitesti': 100,
    'Bucharest': 0
}


# Find path from Arad to Bucharest
path = a_star(graph, heuristics, 'Sibiu', 'Bucharest')
print("Path found:", path)

g=nx.Graph()

for node in graph:
    for n in graph[node]:
        g.add_edge(node,n);

nx.draw(g,with_labels=True);
plt.show();
