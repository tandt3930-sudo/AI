
# ALGORITHM:
# Step 1: Start the program.
# Step 2: Define the graph using an adjacency list with edge costs.
# Step 3: Define heuristic values for each node.
# Step 4: Accept the start node and goal node from the user.
# Step 5: Check whether both nodes exist in the graph.
# Step 6: Initialize OPEN list with the start node.
# Step 7: Initialize an empty VISITED dictionary.
# Step 8: Repeat while OPEN list is not empty:
#         a) Sort OPEN list according to minimum f(n).
#         b) Remove the node having minimum f(n).
#         c) If current node is the goal:
#            Display path and total cost, then stop.
#         d) If a better cost is already visited, skip the node.
#         e) Otherwise, update the visited cost.
# Step 9: Explore all neighboring nodes.
# Step 10: Calculate new actual cost:
#          g(n) = current cost + edge cost
# Step 11: Calculate evaluation function:
#          f(n) = g(n) + h(n)
# Step 12: If a better path is found:
#          Update path and add neighbor to OPEN list.
# Step 13: If OPEN list becomes empty, display No path found.
# Step 14: Stop.

# PYTHON PROGRAM:

# Define graph
graph = {
    'A': [('B', 1), ('C', 4)],
    'B': [('D', 2), ('E', 5)],
    'C': [('F', 3)],
    'D': [('G', 5)],
    'E': [('G', 1)],
    'F': [('G', 2)],
    'G': []
}

# Define heuristic values
h = {
    'A': 7,
    'B': 6,
    'C': 5,
    'D': 5,
    'E': 1,
    'F': 2,
    'G': 0
}

# Take input
start = input("Enter start node: ").upper()
goal = input("Enter goal node: ").upper()

if start not in graph or goal not in graph:
    print("Invalid node!")

else:
    # Initialize OPEN list
    open_list = [(h[start], 0, start, [start])]

    # Initialize VISITED dictionary
    visited = {}

    # Repeat until OPEN list becomes empty
    while open_list:

        # Sort according to f(n)
        open_list.sort()

        # Remove node with minimum f(n)
        f, g, node, path = open_list.pop(0)

        # Check goal node
        if node == goal:
            print("Optimal Path:", " -> ".join(path))
            print("Total Cost:", g)
            break

        # Skip if a better cost is already found
        if node in visited and visited[node] <= g:
            continue

        # Update visited cost
        visited[node] = g

        # Explore neighboring nodes
        for neighbor, cost in graph[node]:

            # Calculate new actual cost
            new_g = g + cost

            # Calculate evaluation function
            new_f = new_g + h[neighbor]

            # Check for a better path
            if neighbor not in visited or new_g < visited[neighbor]:

                # Update path
                new_path = path + [neighbor]

                # Add neighbor to OPEN list
                open_list.append(
                    (new_f, new_g, neighbor, new_path)
                )

    else:
        print("No path found!")
