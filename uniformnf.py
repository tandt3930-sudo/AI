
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
# Step 1: Define graph
graph = {
    'A': [('B', 1), ('C', 4)],
    'B': [('D', 2), ('E', 5)],
    'C': [('F', 3)],
    'D': [('G', 5)],
    'E': [('G', 1)],
    'F': [('G', 2)],
    'G': []
}

# Step 2: Take input
start = input("Enter source node: ").upper()
goal = input("Enter goal node: ").upper()

# Step 3: Check valid nodes
if start not in graph or goal not in graph:
    print("Invalid node!")

else:
    # Step 4: Initialize queue
    queue = [(0, start, [start])]
    visited = {}

    # Step 5: Repeat until queue is empty
    while queue:

        # Sort queue according to minimum cost
        queue.sort()

        # Remove node with minimum cost
        cost, node, path = queue.pop(0)

        # Check visited node
        if node in visited and visited[node] <= cost:
            continue

        visited[node] = cost

        # Check goal node
        if node == goal:
            print("Path:", " -> ".join(path))
            print("Total Cost:", cost)
            break

        # Step 6: Explore neighbors
        for neighbour, weight in graph[node]:

            new_cost = cost + weight

            if neighbour not in visited or new_cost < visited[neighbour]:

                new_path = path + [neighbour]

                # Add neighbor to queue
                queue.append(
                    (new_cost, neighbour, new_path)
                )

    else:
        print("No path found!")
