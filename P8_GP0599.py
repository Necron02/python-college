from collections import deque

A = 7
B = 4
target = 5

# Generating all the possible next states
def next_states(x, y):
    return [
        (A, y),       # Fill Jug A
        (x, B),       # Fill Jug B
        (0, y),       # Empty Jug A
        (x, 0),       # Empty Jug B
        (x-min(x, B-y), y+min(x, B-y)),  # A to B
        (x+min(y, A-x), y-min(y, A-x))   # B to A
    ]

# BFS
def bfs():
    q = deque([((0, 0), [(0, 0)])])
    visited = set()

    while q:
        (x, y), path = q.popleft()

        if x == target or y == target:
            return path

        if (x, y) in visited:
            continue

        visited.add((x, y))

        for state in next_states(x, y):
            if state not in visited:
                q.append((state, path + [state]))

# DFS
def dfs():
    stack = [((0, 0), [(0, 0)])]
    visited = set()

    while stack:
        (x, y), path = stack.pop()

        if x == target or y == target:
            return path

        if (x, y) in visited:
            continue

        visited.add((x, y))

        for state in next_states(x, y):
            if state not in visited:
                stack.append((state, path + [state]))



# Display results
for name, path in [("BFS", bfs()), ("DFS", dfs())]:

    print("\n", name, "Solution:")

    for i, (a, b) in enumerate(path):
        print("Step", i, ": A =", a, "L, B =", b, "L")

    print("Total Operations:", len(path) - 1)