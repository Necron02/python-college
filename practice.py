from collections import deque
import heapq

# graph = {}

# total = int(input("Enter total number of nodes: "))

# for i in range(total):
#     node = input("Enter number of nodes: ")
#     graph[node] = []

# e = int(input("Total edges: "))

# for i in range(e):
#     a = input("Enter first node: ")
#     b = input("Enter second node: ")

#     graph[b].append(a)
#     graph[a].append(b)

graph = {'a': ['b', 'c'], 'b': ['a', 'd', 'e'], 'c': ['a', 'f', 'g'], 'd': ['b'], 'e': ['b'], 'f': ['c'], 'g': ['c']}

source = input("enter source: ")

# def bfs(graph, source):
#     ans = []
#     queue = deque()
#     visited = []

#     queue.append(source)
#     visited.append(source)

#     while queue:
#         e = queue.popleft()
#         ans.append(e)
#         print("flow",ans)
        
#         for neighbour in graph[e]:
#             if neighbour not in visited:
#                 queue.append(neighbour)
#                 visited.append(neighbour)
#     return ans

# print(bfs(graph, source))


# def dfs(node,ans,visited,graph):
#     visited.append(node)
#     ans.append(node)
#     print("flow",ans)
#     for neighbour in graph[node]:
#         if neighbour not in visited:
#             dfs(neighbour,ans, visited, graph)

# visited = []
# ans = []
# dfs(source,ans,visited, graph)
# print(ans)


# def dfs(node,graph,visited, ans):
#     visited.append(node)
#     ans.append(node)
#     for neighbour in graph[node]:
#         if neighbour not in visited:
#             dfs(neighbour,graph,visited,ans)


# visited = []
# ans = []

# dfs(source,graph,visited,ans)
# print(ans)


# def ucs(source,graph):
#     visited = []
#     ans = []
#     pq = []

#     heapq.heappush(pq,(0,source))
#     while pq:
#         cost, node = heapq.heappop(pq)

#         if node not in visited:
#             visited.append(node)
#             ans.append(node)

#             for neighbour, weight in graph[node]:
#                 if neighbour not in visited:
#                     heapq.heappush(pq,(cost + weight,neighbour))

#     return ans

# print(ucs(source,graph))

# def ucs(source,graph):
#     visited = []
#     ans = []
#     pq = []

#     heapq.heappush(pq,(0, source))

#     while pq:
#         cost , node = heapq.heappop(pq)

#         if node not in visited:
#             visited.append(node)
#             ans.append(node)

#             for neighbour, weight in graph[node]:
#                 if neighbour not in visited:
#                     heapq.heappush(pq,(cost + weight, neighbour))

#     return ans


    
        
# def is_safe(row, col, board, n):
#     duprow = row
#     dupcol = col

#     #up check
#     while row > 0 and col > 0:
#         if board[row][col] == "Q":
#             return False

#         row -= 1
#         col -= 1

#     #down arrow
#     while row < n and col > 0:
#         if board[row][col] == "Q":
#             return False
#         row += 1
#         col -= 1

#     #side
#     while col > 0:
#         if board[row][col] =="Q":
#             return False
#         col -= 1
#     return True


def is_safe(row, col, board, n):

    # Upper diagonal
    r = row
    c = col
    while r >= 0 and c >= 0:
        if board[r][c] == "Q":
            return False
        r -= 1
        c -= 1

    # Lower diagonal
    r = row
    c = col
    while r < n and c >= 0:
        if board[r][c] == "Q":
            return False
        r += 1
        c -= 1

    # Left side
    r = row
    c = col
    while c >= 0:
        if board[r][c] == "Q":
            return False
        c -= 1

    return True


def solve(col, board, n):

    if col == n:
        return True

    for row in range(n):

        if is_safe(row, col, board, n):
            board[row][col] = "Q"

            if solve(col + 1, board, n):
                return True

            board[row][col] = "."

    return False


n = int(input("Enter N: "))
board = [["." for i in range(n)] for j in range(n)]

if solve(0, board, n):
    for row in board:
        print(" ".join(row))
else:
    print("No solution")