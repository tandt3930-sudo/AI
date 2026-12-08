
# VACUUM CLEANER AGENT FOR N ROOMS

# Algorithm:
# 1. Input the number of rooms.
# 2. Input the status of each room (V, D, C).
# 3. Find the starting position of the vacuum cleaner (V).
# 4. Check the current room.
# 5. If the room is DUSTY, perform SUCK action.
# 6. Change the room status from DUSTY to CLEAN.
# 7. If the room is CLEAN, move to the next room.
# 8. Repeat until all rooms become CLEAN.
# 9. Display the final room status and total actions.

n = int(input("Enter number of rooms: "))

rooms = []

for i in range(n):
    status = input("Enter status of room " + str(i + 1) +
                   " (V/D/C): ").upper()
    rooms.append(status)

# Find vacuum starting position
position = rooms.index("V")

# Replace vacuum marker with clean status
rooms[position] = "C"

print("\nInitial Room Status:", rooms)
print("Vacuum starts at Room", position + 1)

actions = 0

# Visit every room in order, starting from vacuum position
for i in range(n):

    current = (position + i) % n

    print("\nCurrent Room:", current + 1)

    if rooms[current] == "D":

        print("Perception: DUSTY")
        print("Action: SUCK")

        rooms[current] = "C"
        actions += 1

        print("Room", current + 1, "is now CLEAN")

    else:

        print("Perception: CLEAN")
        print("Action: No cleaning required")

    # Move to next room if more rooms remain
    if i < n - 1:
        print("Action: MOVE")
        actions += 1

print("\n===== FINAL RESULT =====")

for i in range(n):
    print("Room", i + 1, ":", rooms[i])

print("\nAll rooms are CLEAN!")
print("Total Actions:", actions)
