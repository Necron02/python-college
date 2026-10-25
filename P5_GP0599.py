n = int(input("Enter board's size n: "))

board = [-1] * n
solutions = 0

def is_safe(row, col):
    for i in range(row):
        if board[i] == col:
            return False
        #absolute like modulus
        if abs(board[i] - col) == abs(i - row):
            return False

    return True


def solve_for(row):
    global solutions

    if row == n:
        solutions += 1
        print("\nSolution:", solutions)
        print_board()
        return

    for col in range(n):

        print("Trying:", row + 1, col + 1)

        if is_safe(row, col):

            board[row] = col
            print_board()

            solve_for(row + 1)

            print("Backtracking:", row + 1, col + 1)
            board[row] = -1


def print_board():

    for i in range(n):

        for j in range(n):

            if board[i] == j:
                print("Q", end=" ")
            else:
                print(".", end=" ")

        print()

    print()


if n > 1:
    solve_for(0)
    print("Total Solutions:", solutions)
else:
    print("Enter n greater than 1.")