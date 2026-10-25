import heapq

# Take graph input
graph = {}

n = int(input("Enter number of nodes: "))

for i in range(n):
    node = input("Enter node: ")
    graph[node] = []

e = int(input("Enter number of edges: "))

# It makes edge with corresponding nodes with now cost also added 
for i in range(e):
    a = input("Enter first node: ")
    b = input("Enter second node: ")
    cost = int(input("Enter cost: "))

    graph[a].append((b, cost))
    graph[b].append((a, cost))


# Take source and goal
source = input("Enter source node: ")
goal = input("Enter goal node: ")


# Uniform Cost Search
def ucs(graph, source, goal):

    # Priority queue: (total cost, current node, path)
    queue = [(0, source, [source])]

    visited = set()

    print("\nUCS Steps:")

    while queue:

        # Get the path with the lowest cost
        cost, node, path = heapq.heappop(queue)

        if node in visited:
            continue

        visited.add(node)

        print("\nVisited:", node)
        print("Cost:", cost)
        print("Path:", path)
        print("Queue:", queue)

        # Check if goal is reached
        if node == goal:
            print("\nGoal reached!")
            print("UCS Path:", " -> ".join(path))
            print("Total Cost:", cost)
            return

        # Add neighbours to priority queue
        for neighbour, edge_cost in graph[node]:

            if neighbour not in visited:
                new_cost = cost + edge_cost
                new_path = path + [neighbour]

                heapq.heappush(queue, (new_cost, neighbour, new_path))

        print("Queue after adding neighbours:", queue)

    print("\nGoal cannot be reached.")


# Run UCS
ucs(graph, source, goal)