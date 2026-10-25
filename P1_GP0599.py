from collections import deque

# Take graph input
graph = {}

n = int(input("Enter number of nodes: "))

for i in range(n):
    node = input("Enter node: ")
    graph[node] = []

e = int(input("Enter number of edges: "))

# It makes edge with corresponding nodes
for i in range(e):
    a = input("Enter first node: ")
    b = input("Enter second node: ")

    graph[a].append(b)
    graph[b].append(a)


# Take source node
source = input("Enter source node: ")


# BFS using Queue
def bfs(graph, source):

    queue = deque([source])
    visited = [source]

    print("\nBFS Steps:")

    while queue:
        node = queue.popleft()

        print("Visited:", node)
        print("Queue:", list(queue))

        for neighbour in graph[node]:
            if neighbour not in visited:
                visited.append(neighbour)
                queue.append(neighbour)

        print("Queue after adding neighbours:", list(queue))

    print("BFS Traversal:", visited)


# DFS using Stack
def dfs(graph, source):

    stack = [source]
    visited = []

    print("\nDFS Steps:")

    while stack:
        node = stack.pop()

        if node not in visited:
            visited.append(node)

            print("Visited:", node)

            for neighbour in reversed(graph[node]):
                if neighbour not in visited:
                    stack.append(neighbour)

            print("Stack:", stack)

    print("DFS Traversal:", visited)


# Run both
bfs(graph, source)
dfs(graph, source)
