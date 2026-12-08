'''Step 1: Initialize the Environment
1. Set the grid size to 4 × 4.
2. Initialize the agent's starting position as (0, 0).
3. Set the gold position as (0, 3).
4. Set the Wumpus position as (1, 2).
5. Define pit positions as (2,1), (3,0), and (1,3).
6. Create an empty list to store the agent's path.
Step 2: Display the Wumpus World
1. Create a 4 × 4 grid.
2. Display:
   - A for Agent.
   - G for Gold.
   - W for Wumpus.
   - P for Pits.
   - . for Empty cells.
Step 3: Take Movement Input
1. Display four movement options:
   - 1 → Up
   - 2 → Down
   - 3 → Left
   - 4 → Right
2. Accept the user's movement choice.
3. Update the agent's position according to the selected direction.
Step 4: Validate Movement
1. Check whether the new position is inside the 4 × 4 grid.
2. If the position is outside the grid, display an error message.
3. Otherwise, update the agent's position.
4. Store the new position in the path list.
Step 5: Check Game Conditions
1. If the agent reaches the gold:
   - Display "YOU WIN!"
   - Stop the simulation.
2. If the agent reaches the Wumpus:
   - Display "YOU LOSE!"
   - Stop the simulation.
3. If the agent falls into a pit:
   - Display "YOU LOSE!"
   - Stop the simulation.
4. Otherwise, display "Agent is safe!" and continue.
Step 6: Repeat Movement
1. Display the updated grid.
2. Ask the user for the next movement.
3. Repeat Steps 3–5 until the game ends.
Step 7: Display Final Result
1. Display the complete agent path.
2. Calculate and display the total number of moves.
3. If the agent reaches the gold, display SUCCESS.
4. Otherwise, display FAILURE.'''
import random
size = 4
agent = [0, 0]
gold = [0, 3]
wumpus = [1, 2]
pits = [[2, 1], [3, 0], [1, 3]]
path = []
def display_world():
    print("\nWUMPUS WORLD")
    for i in range(size):
        for j in range(size):
            if [i, j] == agent:
                print(" A ", end="")
            elif [i, j] == gold:
                print(" G ", end="")
            elif [i, j] == wumpus:
                print(" W ", end="")
            elif [i, j] in pits:
                print(" P ", end="")
            else:
                print(" . ", end="")
        print()
def move_agent():
    global agent
    while True:
        print("\n1. Up")
        print("2. Down")
        print("3. Left")
        print("4. Right")
        choice = input("Enter your move: ")
        x, y = agent
        if choice == "1":
            x -= 1
        elif choice == "2":
            x += 1
        elif choice == "3":
            y -= 1
        elif choice == "4":
            y += 1
        else:
            print("Invalid choice!")
            continue
        if x < 0 or x >= size or y < 0 or y >= size:
            print("Cannot move outside the grid!")
            continue
        agent = [x, y]
        path.append(tuple(agent))
        break
print("===== WUMPUS WORLD SIMULATION =====")
print("Agent starts at position (0, 0)")
print("Find the Gold and avoid Wumpus and Pits!")
path.append(tuple(agent))
display_world()
while True:
    move_agent()
    print("\nAgent Position:", agent)
    if agent == gold:
        print("\nCongratulations! Agent found the GOLD!")
        print("YOU WIN!")
        break
    elif agent == wumpus:
        print("\nOh No! Agent encountered the WUMPUS!")
        print("GAME OVER! YOU LOSE!")
        break
    elif agent in pits:
        print("\nOh No! Agent fell into a PIT!")
        print("GAME OVER! YOU LOSE!")
        break
    else:
        print("Agent is safe!")
    display_world()
print("\n===== FINAL RESULT =====")
print("Agent Path:")
for position in path:
    print(position, end=" -> ")
print("\n\nTotal Moves:", len(path) - 1)
if agent == gold:
    print("Final Status: SUCCESS")
else:
    print("Final Status: FAILURE")