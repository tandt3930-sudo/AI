
# A STAR (A*) SEARCH ALGORITHM

# ALGORITHM:
# 1. Initialize graph and heuristic values.
# 2. Take source and goal nodes.
# 3. Insert source into priority queue.
# 4. Calculate f(n) = g(n) + h(n).
# 5. Select node with minimum f value.
# 6. If node is goal, return path and cost.
# 7. Otherwise, generate neighboring nodes.
# 8. Update their path costs.
# 9. Repeat until goal is found.
# 10. Display path and total cost.

import heapq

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


def astar(start, goal):

    pq = [(heuristic[start], 0, start, [start])]

    best_cost = {start: 0}

    while pq:

        f, g, node, path = heapq.heappop(pq)

        if node == goal:
            return path, g

        if g > best_cost.get(node, float('inf')):
            continue

        for neighbor, weight in graph[node]:

            new_g = g + weight

            if new_g < best_cost.get(neighbor, float('inf')):

                best_cost[neighbor] = new_g

                new_f = new_g + heuristic[neighbor]

                new_path = path + [neighbor]

                heapq.heappush(
                    pq, (new_f, new_g, neighbor, new_path)
                )

    return None, float('inf')


# Main program
start = input("Enter source node: ").upper()
goal = input("Enter goal node: ").upper()

if start not in graph or goal not in graph:
    print("Invalid node!")

else:
    path, cost = astar(start, goal)

    if path:
        print("Optimal Path:", " -> ".join(path))
        print("Total Cost:", cost)
    else:
        print("No path found!")
