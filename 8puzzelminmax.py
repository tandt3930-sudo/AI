
# 8-PUZZLE PROBLEM USING MINIMAX CONCEPT AND A* SEARCH

# ALGORITHM:
#
# 1. Start the program.
# 2. Define the initial state and goal state.
# 3. Represent blank space using 0.
# 4. Check whether the given puzzle is solvable.
# 5. Find the position of the blank tile.
# 6. Generate all possible moves:
#       a. Up
#       b. Down
#       c. Left
#       d. Right
# 7. Calculate the Manhattan Distance heuristic.
# 8. Calculate the total cost:
#       f(n) = g(n) + h(n)
#       g(n) = Number of moves taken.
#       h(n) = Manhattan Distance.
# 9. Select the state having the minimum total cost.
# 10. Repeat the process until the goal state is reached.
# 11. Store and display the sequence of moves.
# 12. Stop.
#
# MINIMAX CONCEPT:
# 1. MAX selects the move with the highest evaluation.
# 2. MIN selects the move with the lowest evaluation.
# 3. Both players evaluate possible future states.
# 4. Minimax is suitable for adversarial games.
# 5. Standard 8-Puzzle is a single-agent problem, so A* is
#    used here to guarantee the optimal sequence.


import heapq

goal = (1, 2, 3, 4, 5, 6, 7, 8, 0)


# Function to display the puzzle
def display(state):
    print()
    for i in range(0, 9, 3):
        print(state[i], "|", state[i+1], "|", state[i+2])
    print()


# Function to calculate Manhattan Distance
def heuristic(state):
    distance = 0

    for i in range(9):
        if state[i] != 0:
            value = state[i] - 1

            x1 = i // 3
            y1 = i % 3

            x2 = value // 3
            y2 = value % 3

            distance += abs(x1 - x2) + abs(y1 - y2)

    return distance


# Function to generate possible moves
def get_moves(state):
    moves = []

    pos = state.index(0)

    row = pos // 3
    col = pos % 3

    directions = [
        (-1, 0, "Up"),
        (1, 0, "Down"),
        (0, -1, "Left"),
        (0, 1, "Right")
    ]

    for dx, dy, name in directions:
        new_row = row + dx
        new_col = col + dy

        if 0 <= new_row < 3 and 0 <= new_col < 3:
            new_pos = new_row * 3 + new_col

            new_state = list(state)

            new_state[pos], new_state[new_pos] = (
                new_state[new_pos], new_state[pos]
            )

            moves.append((tuple(new_state), name))

    return moves


# Function to check puzzle solvability
def is_solvable(state):
    numbers = [x for x in state if x != 0]

    inversions = 0

    for i in range(len(numbers)):
        for j in range(i + 1, len(numbers)):
            if numbers[i] > numbers[j]:
                inversions += 1

    return inversions % 2 == 0


# Function to solve the puzzle using A*
def solve_puzzle(start):

    if not is_solvable(start):
        print("Puzzle is not solvable!")
        return

    priority_queue = []

    heapq.heappush(
        priority_queue,
        (heuristic(start), 0, start, [])
    )

    visited = set()

    while priority_queue:

        f, g, state, path = heapq.heappop(priority_queue)

        if state in visited:
            continue

        visited.add(state)

        if state == goal:
            print("\nGOAL STATE REACHED!")

            print("\nInitial State:")
            display(start)

            print("Solution Path:")

            for i, (move, new_state) in enumerate(path):
                print("\nMove", i + 1, ":", move)
                display(new_state)

            print("Total Moves:", len(path))
            return

        for new_state, move in get_moves(state):

            if new_state not in visited:

                new_g = g + 1
                new_f = new_g + heuristic(new_state)

                new_path = path + [(move, new_state)]

                heapq.heappush(
                    priority_queue,
                    (new_f, new_g, new_state, new_path)
                )

    print("No solution found!")


# Main program
print("===== 8 PUZZLE PROBLEM =====")

print("Enter the initial state (0 represents blank):")

start = []

for i in range(9):
    value = int(input("Enter value: "))
    start.append(value)

if sorted(start) != list(range(9)):
    print("Invalid input! Enter numbers 0 to 8 exactly once.")
else:
    solve_puzzle(tuple(start))
