
# UNIFORM COST SEARCH (UCS)

# Algorithm:
# 1. Start from the source node with cost 0.
# 2. Insert the source into the priority queue.
# 3. Remove the node having minimum path cost.
# 4. If the node is the goal, return the path and cost.
# 5. Otherwise, explore all neighbouring nodes.
# 6. Calculate the new cost for every neighbour.
# 7. Update the queue if a cheaper path is found.
# 8. Repeat until the goal is found or queue is empty.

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

def uniform_cost_search(start, goal):

    queue = [(0, start, [start])]
    visited = {}

    while queue:

        cost, node, path = heapq.heappop(queue)

        if node in visited and visited[node] <= cost:
            continue

        visited[node] = cost

        if node == goal:
            return path, cost

        for neighbour, weight in graph[node]:

            new_cost = cost + weight

            if neighbour not in visited or new_cost < visited[neighbour]:
                heapq.heappush(
                    queue,
                    (new_cost, neighbour, path + [neighbour])
                )

    return None, None


start = input("Enter source node: ").upper()
goal = input("Enter goal node: ").upper()

path, cost = uniform_cost_search(start, goal)

if path:
    print("Path:", " -> ".join(path))
    print("Total Cost:", cost)
else:
    print("No path found")
