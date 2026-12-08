
# DEPTH FIRST SEARCH (DFS)

# Algorithm:
# 1. Start from the source node.
# 2. Mark the current node as visited.
# 3. Print the current node.
# 4. Visit an unvisited adjacent node recursively.
# 5. Continue until no unvisited adjacent node remains.
# 6. Backtrack and explore other nodes.
# 7. Stop when all reachable nodes are visited.

graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': ['F'],
    'F': []
}

visited = set()

def dfs(node):

    if node not in visited:

        print(node, end=" ")

        visited.add(node)

        for neighbour in graph[node]:
            dfs(neighbour)


start = input("Enter starting node: ").upper()

print("DFS Traversal:")

dfs(start)

