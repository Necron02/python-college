import heapq

# Take graph input
graph = {}

n = int(input("Enter number of nodes: "))

for i in range(n):
    node = input("Enter node: ")
    graph[node] = []

# Take edges
e = int(input("Enter number of edges: "))

for i in range(e):
    a = input("Enter first node: ")
    b = input("Enter second node: ")

    graph[a].append(b)
    graph[b].append(a)

# Take heuristic values
heuristic = {}

print("\nEnter heuristic values:")

for node in graph:
    heuristic[node] = int(input("Heuristic of " + node + ": "))

# Take source and goal
source = input("Enter source node: ")
goal = input("Enter goal node: ")

# Take beam width
beam_width = int(input("Enter beam width: "))

# Best First Search
def best_first_search(graph, heuristic, source, goal):

    # Priority queue: (heuristic, node, path)
    queue = [(heuristic[source], source, [source])]
    visited = set()
    print("\n========== BEST FIRST SEARCH ==========")

    while queue:
        h, node, path = heapq.heappop(queue)
        if node in visited:
            continue
        visited.add(node)

        print("\nCurrent Node:", node)
        print("Heuristic:", h)
        print("Path:", " -> ".join(path))

        # Check if goal is reached
        if node == goal:
            print("\nGoal Reached!")
            print("Final Path:", " -> ".join(path))
            return

        # Add neighbours to queue
        for neighbour in graph[node]:
            if neighbour not in visited:
                new_path = path + [neighbour]
                heapq.heappush(
                    queue,
                    (heuristic[neighbour], neighbour, new_path)
                )

        print("Queue:", queue)

    print("\nGoal cannot be reached.")



# Beam Search
def beam_search(graph, heuristic, source, goal, beam_width):
    # Current nodes and their paths
    current = [(source, [source])]
    visited = set()
    print("\n========== BEAM SEARCH ==========")

    while current:
        print(
            "\nCurrent Beam:",
            [node for node, path in current]
        )
        # Check goal
        for node, path in current:
            print(
                "Node:",
                node,
                "Heuristic:",
                heuristic[node],
                "Path:",
                " -> ".join(path)
            )
            if node == goal:
                print("\nGoal Reached!")
                print("Final Path:", " -> ".join(path))
                return

        next_nodes = []

        # Generate next level
        for node, path in current:
            visited.add(node)
            for neighbour in graph[node]:
                if neighbour not in visited and neighbour not in path:
                    new_path = path + [neighbour]
                    next_nodes.append(
                        (
                            heuristic[neighbour],
                            neighbour,
                            new_path
                        )
                    )

        # Sort according to heuristic
        next_nodes.sort()

        # Keep only best beam_width nodes
        current = []

        for h, node, path in next_nodes[:beam_width]: #here we 

            current.append((node, path))

        print(
            "Selected for next level:",
            [node for node, path in current]
        )

    print("\nGoal cannot be reached.")


# Run both searches

best_first_search(graph,heuristic,source,goal)

beam_search(graph,heuristic,source,goal,beam_width)