
# 8-PUZZLE USING LOCAL BEAM SEARCH

# ALGORITHM:
# 1. Start the program.
# 2. Define the initial state and goal state.
# 3. Set the beam width K.
# 4. Calculate Manhattan Distance heuristic.
# 5. Store the initial state in the beam.
# 6. Generate possible moves of blank space.
# 7. Generate successor states.
# 8. Calculate heuristic for each successor.
# 9. Remove already visited states.
# 10. Sort successor states by heuristic value.
# 11. Select the best K states.
# 12. Repeat until the goal is found or maximum iterations
#     are reached.
# 13. Display initial state, goal state, iterations and path.
# 14. If no solution is found, display failure message.
# 15. Stop.


# Goal state
goal = (1, 2, 3, 4, 5, 6, 7, 8, 0)


# Function to display puzzle
def display(state):

    for i in range(0, 9, 3):
        print(state[i], "|", state[i+1], "|", state[i+2])

    print()


# Manhattan Distance heuristic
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


# Function to check solvability
def is_solvable(state):

    numbers = [x for x in state if x != 0]

    inversions = 0

    for i in range(len(numbers)):
        for j in range(i + 1, len(numbers)):

            if numbers[i] > numbers[j]:
                inversions += 1

    return inversions % 2 == 0


# Local Beam Search algorithm
def local_beam_search(start):

    beam_width = 3
    max_iterations = 1000

    # Each item contains state and its complete path
    beam = [(start, [])]

    visited = {start}

    for iteration in range(max_iterations + 1):

        # Check whether goal is found
        for state, path in beam:

            if state == goal:

                print("\nGOAL STATE REACHED!")

                print("\nInitial State:")
                display(start)

                print("Goal State:")
                display(goal)

                print("Solution Path:")

                for i, (move, new_state) in enumerate(path):

                    print("Move", i + 1, ":", move)
                    display(new_state)

                print("Number of Iterations:", iteration)
                print("Total Moves:", len(path))

                return

        if iteration == max_iterations:
            break

        successors = []

        # Generate successors of all beam states
        for state, path in beam:

            for new_state, move in get_moves(state):

                if new_state not in visited:

                    visited.add(new_state)

                    new_path = path + [(move, new_state)]

                    successors.append(
                        (new_state, new_path)
                    )

        # If no successors are available
        if not successors:
            break

        # Sort states according to Manhattan Distance
        successors.sort(
            key=lambda item: heuristic(item[0])
        )

        # Select best K states
        beam = successors[:beam_width]

    print("\nFAILURE! Goal state not found.")
    print("Number of Iterations:", iteration)


# Main program
print("===== 8 PUZZLE USING LOCAL BEAM SEARCH =====")

print("Enter initial state (0 represents blank):")

start = []

for i in range(9):
    value = int(input("Enter value: "))
    start.append(value)

# Validate input
if sorted(start) != list(range(9)):

    print("Invalid input! Enter numbers 0 to 8 exactly once.")

elif not is_solvable(tuple(start)):

    print("Puzzle is not solvable!")

else:

    start = tuple(start)

    print("\nInitial State:")
    display(start)

    print("Goal State:")
    display(goal)

    local_beam_search(start)
