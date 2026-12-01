# Write Python programs to implement Breadth-First Search (BFS) and Depth-First Search (DFS) for graph traversal.

graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': ['F'],
    'F': []
}

def bfs(start):
    visited = set()
    queue= []
    visited.add(start)
    queue.append(start)
    while len(queue) > 0:
        m=queue.pop(0)
        print (m, end = " ")
        # to find neighbours of the node m
        for neighbour in graph[m]:
            if neighbour not in visited:
                visited.add(neighbour)
                queue.append(neighbour)
    return visited

print("BFS Traversal:")
bfs('A')


def dfs(start_node):
    visited = set()
    stack = [start_node]

    while len(stack) > 0:
        node = stack.pop()

        if node not in visited:
            print(node, end=" ")
            visited.add(node)

            # Push neighbours in reverse order as it is a stack (LIFO)
            for neighbour in reversed(graph[node]):
                if neighbour not in visited:
                    stack.append(neighbour)
    return visited

print("\nDFS Traversal:")
dfs('A')
