# Write a Python program to implement Greedy Best-First Search and A* Search algorithms for shortest path finding.

import heapq

# Graph with edge costs
graph = {
    'A': [('B', 1), ('C', 4)],
    'B': [('D', 2), ('E', 5)],
    'C': [('F', 3)],
    'D': [('G', 3)],
    'E': [('G', 2)],
    'F': [('G', 2)],
    'G': []
}

# Heuristic values (estimated cost to reach G)
heuristic = {
    'A': 6,
    'B': 5,
    'C': 4,
    'D': 3,
    'E': 2,
    'F': 2,
    'G': 0
}


# Greedy Best-First Search
def greedy_best_first_search(start, goal):
    queue = []
    heapq.heappush(queue, (heuristic[start], start, [start]))

    visited = set()

    while queue:
        h, node, path = heapq.heappop(queue)

        if node in visited:
            continue

        visited.add(node)

        if node == goal:
            return path

        for neighbour, cost in graph[node]:
            if neighbour not in visited:
                heapq.heappush(
                    queue,
                    (heuristic[neighbour], neighbour, path + [neighbour])
                )

    return None


# A* Search
def a_star_search(start, goal):
    queue = []
    heapq.heappush(queue, (0, 0, start, [start]))

    visited = set()

    while queue:
        f, g, node, path = heapq.heappop(queue)

        if node in visited:
            continue

        visited.add(node)

        if node == goal:
            return path, g

        for neighbour, cost in graph[node]:
            if neighbour not in visited:
                new_g = g + cost
                new_f = new_g + heuristic[neighbour]

                heapq.heappush(
                    queue,
                    (new_f, new_g, neighbour, path + [neighbour])
                )

    return None, None


# Main program
start = 'A'
goal = 'G'

# Greedy Best-First Search
greedy_path = greedy_best_first_search(start, goal)
print("Greedy Best-First Search:")
print("Path:", " -> ".join(greedy_path))

# A* Search
astar_path, astar_cost = a_star_search(start, goal)
print("\nA* Search:")
print("Path:", " -> ".join(astar_path))
print("Total Cost:", astar_cost)