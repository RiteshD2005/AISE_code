# Write a Python program to implement Uniform Cost Search (UCS) for finding the least-cost path.

from queue import PriorityQueue

def uniform_cost_search(graph, start, goal):
    queue = PriorityQueue()
    queue.put((0, start, [start]))   # (cost, node, path)

    visited = set()

    while not queue.empty():
        cost, node, path = queue.get()

        if node in visited:
            continue

        visited.add(node)

        # Goal reached
        if node == goal:
            return cost, path

        # Add neighbouring nodes
        for neighbour, edge_cost in graph[node]:
            if neighbour not in visited:
                queue.put((cost + edge_cost, neighbour, path + [neighbour]))

    return None, []


# Graph representation
graph = {
    'A': [('B', 1), ('C', 4)],
    'B': [('D', 2), ('C', 2)],
    'C': [('D', 1), ('G', 5)],
    'D': [('G', 3)],
    'G': []
}

# Start and goal
start = 'A'
goal = 'G'

cost, path = uniform_cost_search(graph, start, goal)

print("Least Cost Path:", " -> ".join(path))
print("Total Cost:", cost)