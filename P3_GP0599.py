# Take graph input
graph = {}

n = int(input("Enter number of nodes: "))

for i in range(n):
    node = input("Enter node: ")
    graph[node] = []


e = int(input("Enter number of edges: "))

# Take edges
for i in range(e):
    a = input("Enter first node: ")
    b = input("Enter second node: ")

    # Undirected graph
    graph[a].append(b)
    graph[b].append(a)


# Take source and goal from the user
source = input("Enter source node: ")
goal = input("Enter goal node: ")

# Take initial depth threshold
initial_depth = int(input("Enter initial depth threshold: "))


#Depth Limited Search
def dls(node, goal, graph, limit, depth, path):

    print("\nCurrent Node:", node)
    print("Current Path:", " -> ".join(path))
    print("Current Depth:", depth)
    print("Depth Limit:", limit)

    # Check ifgoal is reached
    if node == goal:
        return path.copy()

    # Stop if depth limit is reached
    if depth == limit:
        print("Depth limit reached at:", node)
        return None

    # Explore neighbours
    for neighbour in graph[node]:
        if neighbour not in path:
            # Go to neighbour
            path.append(neighbour)
            # To search i have used recursion here calling the dls function itself 
            result = dls(
                neighbour,
                goal,
                graph,
                limit,
                depth + 1,
                path
            )

            # If goal is found
            if result is not None:
                return result

            # Backtracking
            path.pop()

    # Goal not found in this branch
    return None


# Iterative Deepening DFS
def iddfs(graph, source, goal, initial_depth):

    depth_limit = initial_depth
    while True:
        print("\n" + "=" * 40)
        print("Searching with Depth Limit:", depth_limit)
        print("=" * 40)

        # Start Depth Limited Search
        result = dls(
            source,
            goal,
            graph,
            depth_limit,
            0,
            [source]
        )

        # Goal found
        if result is not None:

            print("\nGoal Reached!")
            print("Final Path:", " -> ".join(result))
            print("Goal Depth:", len(result) - 1)

            return

        # Goal not found at current depth
        print("\nGoal not found at depth:", depth_limit)

        # Increase depth limit
        depth_limit += 1


# Run IDDFS through the function
iddfs(graph, source, goal, initial_depth)