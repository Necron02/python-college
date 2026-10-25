15# importing maths 
import math

graph = {}
utility = {}

n = int(input("Enter number of nodes: "))

# taking the game tree input
for i in range(n):
    node = input("Enter node: ")
    children = input("Enter children (- for terminal): ").split()

    if children == ["-"]:
        graph[node] = []
        utility[node] = int(input("Enter utility: "))
    else:
        graph[node] = children


root = list(graph.keys())[0]


# display the tree
def show(node, level=0):
    print("  " * level + node, end="")

    if not graph[node]:
        print(" ->", utility[node])
    else:
        print()

        for child in graph[node]:
            show(child, level + 1)


# minimax function
def minimax(node, depth=0):

    if not graph[node]:
        return utility[node]

    values = [minimax(child, depth + 1) for child in graph[node]]

    if depth % 2 == 0:       # max level
        return max(values)
    else:                    # min level
        return min(values)


pruned = []


# alpha beta pruning
def alpha_beta(node, depth=0, alpha=-math.inf, beta=math.inf):

    if not graph[node]:
        return utility[node]

    if depth % 2 == 0:       # Max node
        value = -math.inf

        for i, child in enumerate(graph[node]):
            value = max(value, alpha_beta(child, depth + 1, alpha, beta))
            alpha = max(alpha, value)

            if alpha >= beta:
                pruned.extend(graph[node][i + 1:])
                break

        return value

    else:                    # Min node
        value = math.inf

        for i, child in enumerate(graph[node]):
            value = min(value, alpha_beta(child, depth + 1, alpha, beta))
            beta = min(beta, value)

            if alpha >= beta:
                pruned.extend(graph[node][i + 1:])
                break

        return value


print("\n--- SEARCH TREE ---")
show(root)

print("\n\nMinimax value:", minimax(root))


print("\n--- ALPHA BETA PRUNING ---")
value = alpha_beta(root)

print("Alpha Beta value:", value)

print("\nPruned nodes:", pruned if pruned else "None")