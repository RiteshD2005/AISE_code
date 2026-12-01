# Map Coloring using Backtracking

colors = ["Red", "Green", "Blue"]

graph = {
    "A": ["B", "C"],
    "B": ["A", "C", "D"],
    "C": ["A", "B", "D"],
    "D": ["B", "C"]
}

color = {}

def is_safe(region, c):
    for neighbor in graph[region]:
        if color.get(neighbor) == c:
            return False
    return True

def backtracking(regions):
    if not regions:
        return True

    region = regions[0]

    for c in colors:
        if is_safe(region, c):
            color[region] = c

            if backtracking(regions[1:]):
                return True

            del color[region]

    return False

if backtracking(list(graph.keys())):
    print("Map Coloring Solution:")
    for region, c in color.items():
        print(region, ":", c)
else:
    print("No solution found")
