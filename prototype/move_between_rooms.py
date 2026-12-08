"""Module Six Milestone starter for the simplified movement prototype."""

# A dictionary for the simplified dragon text game.
# The dictionary links a room to other rooms.
rooms = {
    "Great Hall": {"south": "Bedroom"},
    "Bedroom": {"north": "Great Hall", "east": "Cellar"},
    "Cellar": {"west": "Bedroom"},
}


def movebetweenrooms(player, direction):    #Player movement
    current_room = player

    if direction in rooms[current_room]:    #Check if a room is in direction input
        current_room = rooms[current_room][direction]
    else:
        print("There is nothing in that direction!")

    return current_room #Return the updated player state


def displayinstructions():  #Starting instructions

    print("Simplified Dragon Text Game\n\n"
          "Move commands: go South, go North, go East, go West\n"
          "Press ENTER to exit\n")


def main():
    displayinstructions()
    current_room = "Great Hall"

    while True:
        print(f"\nYou are in the {current_room}")
        print("-" * 35)
        move = input("Enter your move:\n").strip()

        if move.lower() == "exit":     # Exit command
            print("Thanks for playing the game. Hope you enjoyed it.")
            break

        if " " not in move:      # Validate two-word move command
            print("Invalid input!")
            continue

        action, arg = move.split(" ", 1)

        if action.lower() == "go":
            current_room = movebetweenrooms(current_room, arg.lower())
        else:
            print("Invalid input!")

        if current_room == "Cellar":    # Game ending
            print("You've made it to the Cellar...Congratulations! Game Over!")
            break

if __name__ == "__main__":
    main()
