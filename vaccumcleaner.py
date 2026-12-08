
# VACUUM CLEANER AGENT USING FOUR TYPES OF AGENTS

# Environment:
# Each room can be CLEAN or DIRTY.
# The vacuum cleaner starts from room A.
#
# 1. SIMPLE REFLEX AGENT:
#    - Takes decisions using only current perception.
#    - If current room is DIRTY, clean it.
#    - Otherwise, move to the next room.
#
# 2. MODEL-BASED REFLEX AGENT:
#    - Maintains an internal model of room conditions.
#    - Updates the model after every perception.
#    - Uses the model to decide the next action.
#
# 3. GOAL-BASED AGENT:
#    - Defines the goal as cleaning all rooms.
#    - Checks the current state against the goal.
#    - Moves towards rooms that are still dirty.
#
# 4. UTILITY-BASED AGENT:
#    - Assigns utility to possible actions.
#    - Cleaning a dirty room gives positive utility.
#    - Moving towards a dirty room is preferred.
#    - Avoids unnecessary movements.
#
# Finally, display the final condition of all rooms.

def display_rooms(rooms):
    for room, status in rooms.items():
        print(room, ":", status)


# 1. SIMPLE REFLEX AGENT

def simple_reflex_agent(rooms):

    print("\n===== SIMPLE REFLEX AGENT =====")

    location = 0
    room_names = list(rooms.keys())

    while location < len(room_names):

        room = room_names[location]
        perception = rooms[room]

        print("\nCurrent Room:", room)
        print("Perception:", perception)

        if perception == "DIRTY":
            print("Action: SUCK")
            rooms[room] = "CLEAN"
            print(room, "has been cleaned.")

        else:
            print("Action: MOVE")
            location += 1

        if location < len(room_names) and rooms[room] == "CLEAN":
            print("Moving to next room.")

    print("\nFinal Room Status:")
    display_rooms(rooms)


# 2. MODEL-BASED REFLEX AGENT

def model_based_agent(rooms):

    print("\n===== MODEL-BASED REFLEX AGENT =====")

    location = 0
    room_names = list(rooms.keys())

    model = {}

    while location < len(room_names):

        room = room_names[location]

        # Update internal model using current perception
        perception = rooms[room]
        model[room] = perception

        print("\nCurrent Room:", room)
        print("Perception:", perception)
        print("Updated Internal Model:", model)

        if model[room] == "DIRTY":
            print("Action: SUCK")
            rooms[room] = "CLEAN"
            model[room] = "CLEAN"
            print(room, "has been cleaned.")

        else:
            print("Action: MOVE")
            location += 1

    print("\nFinal Internal Model:")
    display_rooms(model)

    print("\nFinal Room Status:")
    display_rooms(rooms)


# 3. GOAL-BASED AGENT

def goal_based_agent(rooms):

    print("\n===== GOAL-BASED AGENT =====")

    location = 0
    room_names = list(rooms.keys())

    # Goal: All rooms must be CLEAN
    goal = {room: "CLEAN" for room in rooms}

    while True:

        print("\nCurrent Room Status:")
        display_rooms(rooms)

        # Check whether the goal is achieved
        if rooms == goal:
            print("\nGoal Achieved! All rooms are clean.")
            break

        room = room_names[location]

        print("\nCurrent Room:", room)

        if rooms[room] == "DIRTY":
            print("Action: SUCK")
            rooms[room] = "CLEAN"
            print(room, "has been cleaned.")

        else:
            print("Action: MOVE")
            location = (location + 1) % len(room_names)


# 4. UTILITY-BASED AGENT

def utility_based_agent(rooms):

    print("\n===== UTILITY-BASED AGENT =====")

    location = 0
    room_names = list(rooms.keys())

    while True:

        dirty_rooms = [
            room for room in room_names
            if rooms[room] == "DIRTY"
        ]

        if not dirty_rooms:
            print("\nAll rooms are clean!")
            break

        current_room = room_names[location]

        print("\nCurrent Room:", current_room)
        print("Dirty Rooms:", dirty_rooms)

        # Utility values for available actions
        if rooms[current_room] == "DIRTY":

            suck_utility = 10
            move_utility = 0

            print("SUCK Utility:", suck_utility)
            print("MOVE Utility:", move_utility)

            if suck_utility > move_utility:
                print("Selected Action: SUCK")
                rooms[current_room] = "CLEAN"
                print(current_room, "has been cleaned.")

        else:

            # Find the nearest dirty room in circular order
            next_location = None

            for step in range(1, len(room_names) + 1):
                index = (location + step) % len(room_names)

                if rooms[room_names[index]] == "DIRTY":
                    next_location = index
                    break

            move_utility = 5
            suck_utility = 0

            print("SUCK Utility:", suck_utility)
            print("MOVE Utility:", move_utility)

            if move_utility > suck_utility:
                print("Selected Action: MOVE")
                location = next_location
                print("Moving to room:", room_names[location])

    print("\nFinal Room Status:")
    display_rooms(rooms)


# MAIN PROGRAM

n = int(input("Enter number of rooms: "))

rooms = {}

for i in range(n):
    room = input("Enter room name: ").upper()
    status = input("Enter status (CLEAN/DIRTY): ").upper()

    rooms[room] = status

print("\nInitial Room Status:")
display_rooms(rooms)

# Create separate copies so each agent gets the same initial environment
import copy

simple_reflex_agent(copy.deepcopy(rooms))
model_based_agent(copy.deepcopy(rooms))
goal_based_agent(copy.deepcopy(rooms))
utility_based_agent(copy.deepcopy(rooms))

