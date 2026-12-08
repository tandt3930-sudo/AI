
# ITERATIVE DEEPENING A* (IDA*) SEARCH

# ALGORITHM:
# 1. Initialize graph and heuristic values.
# 2. Take source and goal nodes.
# 3. Set threshold = h(source).
# 4. Calculate f(n) = g(n) + h(n).
# 5. Perform depth-first search.
# 6. If f(n) exceeds threshold, return f(n).
# 7. If goal is reached, return solution path.
# 8. Find minimum exceeded f value.
# 9. Increase threshold to that value.
# 10. Repeat until goal is found.
# 11. Display path and total cost.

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


def ida_star(start, goal):

    threshold = heuristic[start]

    path = [start]

    def search(node, g, threshold):

        f = g + heuristic[node]

        if f > threshold:
            return f, None

        if node == goal:
            return f, path.copy()

        minimum = float('inf')

        for neighbor, weight in graph[node]:

            if neighbor not in path:

                path.append(neighbor)

                result, found = search(
                    neighbor,
                    g + weight,
                    threshold
                )

                if found is not None:
                    return result, found

                minimum = min(minimum, result)

                path.pop()

        return minimum, None

    while True:

        result, found = search(start, 0, threshold)

        if found is not None:

            cost = 0

            for i in range(len(found) - 1):
                for neighbor, weight in graph[found[i]]:
                    if neighbor == found[i + 1]:
                        cost += weight
                        break

            return found, cost

        if result == float('inf'):
            return None, float('inf')

        threshold = result


# Main program
start = input("Enter source node: ").upper()
goal = input("Enter goal node: ").upper()

if start not in graph or goal not in graph:
    print("Invalid node!")

else:
    path, cost = ida_star(start, goal)

    if path:
        print("Optimal Path:", " -> ".join(path))
        print("Total Cost:", cost)
    else:
        print("No path found!")
