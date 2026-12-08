
# BREADTH FIRST SEARCH (BFS)

# Algorithm:
# 1. Start from the source node.
# 2. Create an empty queue.
# 3. Insert the source node into the queue.
# 4. Mark the source node as visited.
# 5. Remove the front node from the queue.
# 6. Print the removed node.
# 7. Visit all unvisited adjacent nodes.
# 8. Mark them visited and insert them into the queue.
# 9. Repeat until the queue becomes empty.

graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': ['F'],
    'F': []
}

visited = set()

queue = []

def bfs(start):

    visited.add(start)

    queue.append(start)

    while queue:

        node = queue.pop(0)

        print(node, end=" ")

        for neighbour in graph[node]:

            if neighbour not in visited:

                visited.add(neighbour)

                queue.append(neighbour)


start = input("Enter starting node: ").upper()

print("BFS Traversal:")

bfs(start)
