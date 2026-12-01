# Write a Python program to implement the Hill Climbing algorithm for solving an optimization problem

# import random

# def attacks(board):
#     count = 0
#     for i in range(8):
#         for j in range(i + 1, 8):
#             if board[i] == board[j] or abs(board[i]-board[j]) == abs(i-j):
#                 count += 1
#     return count

# def hill_climbing():
#     board = [random.randint(0, 7) for i in range(8)]

#     while True:
#         best = board[:]

#         for i in range(8):
#             for j in range(8):
#                 new = board[:]
#                 new[i] = j

#                 if attacks(new) < attacks(best):
#                     best = new

#         if attacks(best) >= attacks(board):
#             return board

#         board = best

# board = hill_climbing()

# print("Final Board:")
# for i in range(8):
#     print(" ".join("Q" if board[j] == i else "-" for j in range(8)))

# print("Attacking pairs:", attacks(board))


import random

def heuristic(state):
    conflicts = 0
    for i in range(8):
        for j in range(i + 1, 8):
            if state[i] == state[j] or abs(state[i] - state[j]) == abs(i - j):
                conflicts += 1
    return conflicts

def hill_climbing():
    state = [random.randint(0, 7) for _ in range(8)]

    while True:
        current = heuristic(state)

        if current == 0:
            return state

        best_state = state[:]
        best_value = current

        for col in range(8):
            for row in range(8):
                if state[col] != row:
                    neighbor = state[:]
                    neighbor[col] = row
                    value = heuristic(neighbor)

                    if value < best_value:
                        best_value = value
                        best_state = neighbor

        if best_value >= current:
            state = [random.randint(0, 7) for _ in range(8)]
        else:
            state = best_state

def display(state):
    for row in range(8):
        for col in range(8):
            print("Q" if state[col] == row else ".", end=" ")
        print()

solution = hill_climbing()
print("Solution found:", solution)
display(solution)