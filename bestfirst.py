
# RECURSIVE BEST-FIRST SEARCH (RBFS)

# ALGORITHM:
# 1. Initialize graph and heuristic values.
# 2. Take source and goal nodes.
# 3. Start recursive search from source.
# 4. Calculate f(n) = g(n) + h(n).
# 5. Generate successor nodes.
# 6. Sort successors by f value.
# 7. Select the best successor.
# 8. Set alternative cost limit.
# 9. Explore best successor recursively.
# 10. If limit is exceeded, backtrack.
# 11. Update the backed-up f value.
# 12. Repeat until goal is found.
# 13. Display path and total cost.

graph = {
    'A': [('B', 1), ('C', 4)],
    'B': [('D', 2), ('E', 5)],
    'C': [('F', 3)],
    'D': [('G', 5)],
    'E': [('G', 1)],
    'F': [('G', 2)],
    'G': []
}

heuristic = {
    'A': 7,
    'B': 6,
    'C': 5,
    'D': 5,
    'E': 1,
    'F': 2,
    'G': 0
}


def rbfs(start, goal):

    def search(node, g, limit, path, f_value):

        if node == goal:
            return path, g, f_value

        successors = []

        for neighbor, weight in graph[node]:

            if neighbor not in path:

                new_g = g + weight

                new_f = max(
                    f_value,
                    new_g + heuristic[neighbor]
                )

                successors.append([
                    neighbor,
                    new_g,
                    new_f,
                    path + [neighbor]
                ])

        if not successors:
            return None, float('inf'), float('inf')

        while True:

            successors.sort(key=lambda x: x[2])

            best = successors[0]

            if best[2] > limit:
                return None, float('inf'), best[2]

            if len(successors) > 1:
                alternative = successors[1][2]
            else:
                alternative = float('inf')

            result_path, result_cost, new_f = search(
                best[0],
                best[1],
                min(limit, alternative),
                best[3],
                best[2]
            )

            best[2] = new_f

            if result_path is not None:
                return result_path, result_cost, best[2]

    return search(
        start,
        0,
        float('inf'),
        [start],
        heuristic[start]
    )[:2]


# Main program
start = input("Enter source node: ").upper()
goal = input("Enter goal node: ").upper()

if start not in graph or goal not in graph:
    print("Invalid node!")

else:
    path, cost = rbfs(start, goal)

    if path:
        print("Optimal Path:", " -> ".join(path))
        print("Total Cost:", cost)
    else:
        print("No path found!")
