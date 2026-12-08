
# N-QUEENS PROBLEM USING GENETIC ALGORITHM

# ALGORITHM:
# 1. Start the program.
# 2. Read the value of N.
# 3. Represent each chromosome as a list of N integers.
# 4. Generate an initial population randomly.
# 5. Calculate the fitness of each chromosome.
# 6. Fitness = Number of non-attacking queen pairs.
# 7. Maximum fitness = N * (N - 1) / 2.
# 8. If maximum fitness is achieved, display the solution.
# 9. Otherwise, perform selection.
# 10. Apply crossover to selected parents.
# 11. Apply mutation to offspring.
# 12. Create the next generation.
# 13. Repeat until a solution is found or maximum iterations
#     are reached.
# 14. Display initial state, goal state, iterations and solution.
# 15. Stop.

import random


# Function to calculate fitness
def fitness(chromosome):

    n = len(chromosome)
    conflicts = 0

    for i in range(n):
        for j in range(i + 1, n):

            # Check diagonal attack
            if abs(chromosome[i] - chromosome[j]) == abs(i - j):
                conflicts += 1

    total_pairs = n * (n - 1) // 2

    return total_pairs - conflicts


# Function to generate a random chromosome
def create_chromosome(n):

    chromosome = list(range(n))
    random.shuffle(chromosome)

    return chromosome


# Function for selection
def selection(population):

    population.sort(key=fitness, reverse=True)

    return population[0], population[1]


# Function for crossover
def crossover(parent1, parent2):

    n = len(parent1)

    point = random.randint(1, n - 1)

    child = parent1[:point] + parent2[point:]

    # Repair duplicate rows
    missing = [x for x in range(n) if x not in child]

    seen = set()

    for i in range(n):
        if child[i] in seen:
            child[i] = missing.pop(0)
        else:
            seen.add(child[i])

    return child


# Function for mutation
def mutation(chromosome):

    n = len(chromosome)

    if random.random() < 0.2:

        i, j = random.sample(range(n), 2)

        chromosome[i], chromosome[j] = (
            chromosome[j], chromosome[i]
        )

    return chromosome


# Function to display chessboard
def display_board(chromosome):

    n = len(chromosome)

    for i in range(n):

        for j in range(n):

            if chromosome[j] == i:
                print("Q", end=" ")
            else:
                print(".", end=" ")

        print()


# Main Genetic Algorithm
def genetic_algorithm(n):

    population_size = 100
    max_iterations = 1000

    max_fitness = n * (n - 1) // 2

    # Initial population
    population = [
        create_chromosome(n)
        for i in range(population_size)
    ]

    initial_state = population[0][:]

    print("\nInitial State:")
    print(initial_state)
    display_board(initial_state)

    # Evolution process
    for iteration in range(1, max_iterations + 1):

        population.sort(key=fitness, reverse=True)

        # Check goal state
        if fitness(population[0]) == max_fitness:

            solution = population[0]

            print("\nGoal State:")
            print(solution)
            display_board(solution)

            print("\nSolution Found!")
            print("Number of Iterations:", iteration)

            print("\nFinal Solution Path:")
            print("Initial State -> Genetic Evolution -> Goal State")

            return

        new_population = []

        # Elitism: preserve the best chromosome
        new_population.append(population[0][:])

        while len(new_population) < population_size:

            # Selection
            parent1, parent2 = selection(population)

            # Crossover
            child = crossover(parent1, parent2)

            # Mutation
            child = mutation(child)

            new_population.append(child)

        population = new_population

    print("\nFailure! Solution not found.")
    print("Maximum Iterations:", max_iterations)


# Main program
print("===== N-QUEENS USING GENETIC ALGORITHM =====")

n = int(input("Enter the value of N: "))

if n < 1:
    print("Enter a positive value of N.")

elif n == 2 or n == 3:
    print("No solution exists for N =", n)

elif n == 1:
    print("\nInitial State:")
    print("[0]")
    display_board([0])

    print("\nGoal State:")
    print("[0]")
    display_board([0])

    print("Solution Found!")
    print("Number of Iterations: 0")

else:
    genetic_algorithm(n)
