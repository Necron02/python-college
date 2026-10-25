import math #for getting the infinte value from maths module


# we have devined graph
graph = {}
utility = {}

n = int(input("Enter number of nodes: "))

# We are creating nodes here
for i in range(n):
    node = input("Enter node: ")
    graph[node] = []

e = int(input("Enter number of edges: "))

# taking edgesand establishing relationship
for i in range(e):
    a = input("Enter parent: ")
    b = input("Enter child: ")
    graph[a].append(b)

# utility of terminal nodes
for node in graph:
    if not graph[node]:
        utility[node] = int(input("Utility of " + node + ": "))

root = input("Enter root node: ")

# This is to show the tree of the graph

def show(node, level=0):
    print("  " * level + node, end="")
    if not graph[node]:
        print(" ->", utility[node])
    else:
        print()
        for child in graph[node]:
            show(child, level + 1)

# this is the minimax algo rith code with recursions

def minimax(node, depth=0):
    if not graph[node]:
        return utility[node]

    values = [minimax(child, depth + 1)
              for child in graph[node]]

    if depth % 2 == 0:
        return max(values)
    return min(values)

pruned = []

# we have defined alpha beta vlaues here 
# alpha is set to -ve and beta to +ve as alpha is bound to increase so any small change will be set
# beta is vice versa..
def alpha_beta(node, depth=0, alpha=-math.inf, beta=math.inf):
    if not graph[node]:
        print("Visited terminal:", node, "=", utility[node])
        return utility[node]

    # Maximum node
    if depth % 2 == 0:  
        value = -math.inf
        for i, child in enumerate(graph[node]):
            value = max(value, alpha_beta(
                child, depth + 1, alpha, beta))
            alpha = max(alpha, value)
            print(f"current alpha: {alpha}")
            if alpha >= beta:
                pruned.extend(graph[node][i + 1:])
                print("Pruned children:", graph[node][i + 1:])
                break
        return value


    # Min node
    else:  
        value = math.inf
        for i, child in enumerate(graph[node]):
            value = min(value, alpha_beta(
                child, depth + 1, alpha, beta))
            beta = min(beta, value)
            print(f"current beta: {beta}")

            if alpha >= beta:
                pruned.extend(graph[node][i + 1:])
                print("Pruned children:", graph[node][i + 1:])
                break
        return value

print("\n--- SEARCH TREE ---")
show(root)

print("\nMinimax value:", minimax(root))

print("\n--- ALPHA BETA PRUNING ---")
value = alpha_beta(root)
print(f"Alpha-Beta  search value: {value}")
print("Pruned nodes:", pruned if pruned else "None")
