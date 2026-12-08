
# N-QUEENS USING HILL CLIMBING ALGORITHM

# ALGORITHM:
# 1. Start the program.
# 2. Read N from the user.
# 3. Represent each state as a list of N integers.
# 4. Generate a random initial state.
# 5. Calculate heuristic using attacking queen pairs.
# 6. Generate neighboring states by moving queens.
# 7. Apply the selected Hill Climbing variant:
#       a. Simple Hill Climbing:
#          Select the first better neighbor.
#       b. Stochastic Hill Climbing:
#          Randomly select a better neighbor.
#       c. Random Walk:
#          Randomly select a neighboring state.
#       d. Random Restart:
#          Restart with a new random state if stuck.
# 8. Repeat until heuristic becomes zero.
# 9. Display initial state, goal state, iterations and path.
# 10. If no solution is found, display failure.
# 11. Stop.

import random


# Function to calculate heuristic
def heuristic(state):

    n = len(state)
    conflicts = 0

    for i in range(n):
        for j in range(i + 1, n):

            if abs(state[i] - state[j]) == abs(i - j):
                conflicts += 1

    return conflicts


# Function to generate random state
def random_state(n):

    state = list(range(n))
    random.shuffle(state)

    return state


# Function to generate neighboring states
def get_neighbors(state):

    neighbors = []
    n = len(state)

    for col in range(n):

        for row in range(n):

            if row != state[col]:

                new_state = state.copy()
                new_state[col] = row

                neighbors.append(new_state)

    return neighbors


# Function to display chessboard
def display_board(state):

    n = len(state)

    for row in range(n):

        for col in range(n):

            if state[col] == row:
                print("Q", end=" ")
            else:
                print(".", end=" ")

        print()


# Simple Hill Climbing
def simple_hill_climbing(n, start):

    current = start.copy()
    path = [current.copy()]
    iterations = 0

    while True:

        if heuristic(current) == 0:
            return current, path, iterations

        neighbors = get_neighbors(current)
        better = False

        random.shuffle(neighbors)

        for neighbor in neighbors:

            iterations += 1

            if heuristic(neighbor) < heuristic(current):

                current = neighbor
                path.append(current.copy())
                better = True
                break

        if not better:
            return None, path, iterations


# Stochastic Hill Climbing
def stochastic_hill_climbing(n, start):

    current = start.copy()
    path = [current.copy()]
    iterations = 0

    while True:

        if heuristic(current) == 0:
            return current, path, iterations

        neighbors = get_neighbors(current)

        better_neighbors = []

        for neighbor in neighbors:

            iterations += 1

            if heuristic(neighbor) < heuristic(current):
                better_neighbors.append(neighbor)

        if not better_neighbors:
            return None, path, iterations

        current = random.choice(better_neighbors)
        path.append(current.copy())


# Random Walk
def random_walk(n, start):

    current = start.copy()
    path = [current.copy()]
    iterations = 0
    max_iterations = 10000

    while iterations < max_iterations:

        if heuristic(current) == 0:
            return current, path, iterations

        neighbors = get_neighbors(current)

        current = random.choice(neighbors)

        path.append(current.copy())
        iterations += 1

    return None, path, iterations


# Random Restart Hill Climbing
def random_restart(n):

    total_iterations = 0
    all_paths = []

    max_restarts = 1000

    for restart in range(max_restarts):

        start = random_state(n)

        solution, path, iterations = simple_hill_climbing(n, start)

        total_iterations += iterations
        all_paths.append(path)

        if solution is not None:
            return start, solution, path, total_iterations, restart + 1

    return None, None, [], total_iterations, max_restarts


# Main program
print("===== N-QUEENS HILL CLIMBING =====")

n = int(input("Enter the value of N: "))

if n < 1:

    print("Enter a positive value of N.")

elif n == 2 or n == 3:

    print("No solution exists for N =", n)

elif n == 1:

    print("\nInitial State: [0]")
    display_board([0])

    print("\nGoal State: [0]")
    display_board([0])

    print("Solution Found!")
    print("Number of Iterations: 0")

else:

    print("\nSelect Algorithm:")
    print("1. Simple Hill Climbing")
    print("2. Stochastic Hill Climbing")
    print("3. Random Walk")
    print("4. Random Restart")

    choice = int(input("Enter your choice: "))

    start = random_state(n)

    print("\nInitial State:", start)
    display_board(start)

    if choice == 1:

        solution, path, iterations = simple_hill_climbing(n, start)

    elif choice == 2:

        solution, path, iterations = stochastic_hill_climbing(n, start)

    elif choice == 3:

        solution, path, iterations = random_walk(n, start)

    elif choice == 4:

        start, solution, path, iterations, restarts = random_restart(n)

        print("\nNumber of Restarts:", restarts)

    else:

        print("Invalid choice!")
        solution = None
        path = []
        iterations = 0

    if solution is not None:

        print("\nGOAL STATE:")
        print(solution)
        display_board(solution)

        print("\nSOLUTION PATH:")

        for i, state in enumerate(path):
            print("Step", i, ":", state)

        print("\nSolution Found!")
        print("Number of Iterations:", iterations)

    else:

        print("\nFAILURE! Solution not found.")
        print("Number of Iterations:", iterations)

