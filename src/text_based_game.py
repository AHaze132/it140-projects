
#AUSTIN HAYES


#Show Instruction Function
def show_instructions():
    print("Welcome to the King of the Underworld's Dungeon!")
    print("In order to win, you must collect all 6 items. Be careful of his Dragon, he's hungry.")
    print("Move Commands: 'Go North', 'Go South', 'Go East', 'Go West'.")
    print("Add to Inventory: 'Get item'")
    return

#Setup Game function
def setup_game():
    #using global variables
    global current_room
    global current_inventory
    global rooms
    #dictonary for linking rooms
    #for each room except the Start room and villain room
    current_room = "Dungeon Entrance"
    current_inventory = []
    rooms = {
    'Dungeon Entrance': {'west': 'Sewers', 'item': ''},
    'Sewers': {'south': 'Sewer Reward Room', 'east': 'Dungeon Entrance', 'item': 'Holy Enchantment'},
    'Sewer Reward Room': {'north':'Sewers', 'east': 'District of Despair', 'item': 'Sword'},
    'District of Despair': {'west': 'Sewer Reward Room', 'south': 'District of Despair Reward Room', 'item': 'Enchantment of Resistance'},
    'District of Despair Reward Room': {'north':'District of Despair', 'east': 'Abyss', 'item': 'Shield'},
    'Abyss': {'west': 'District of Despair Reward Room', 'south': 'Abyss Reward Room', 'item': 'Enchantment of Strength'},
    'Abyss Reward Room': {'north': 'Abyss', 'west': 'Throne Room', 'item': 'Throne Room Key'}
}

#Get current room information
def get_room_information(room_name):
    print("You are in the " + room_name)
    print(f"Inventory: [{', '.join(current_inventory)}]")
    items = rooms[room_name]['item']
    directions = [key for key in rooms[current_room] if key != 'item']
    print("Available directions:", ", ".join(directions))
    if items and items not in current_inventory:
        print("Items in this room are: " + items)
    else:
        print("There are no items in this room.")
    print("--------------------------------------")

#Gets user input for move decision
def get_user_input():
    #referencing global current_room
    global current_room
    global current_inventory
    current_answer = input("Enter your move: ")
    print("You have entered " + current_answer)

    temp_answer = check_answer(current_answer.strip())
    if temp_answer == "error":
        print("Invalid input. Please try again.")
    elif temp_answer == "item":
        #check to see if inventory contains item
        if rooms[current_room]["item"] not in current_inventory:
            print("Adding " + rooms[current_room]["item"] + " to Inventory")
            #append item to inventory
            current_inventory.append(rooms[current_room]["item"])
        else:
            print("You have already collected the item in this room.")
    else:
        current_room = temp_answer

#Switch Statement for Move
def check_answer(answer):
    match answer.lower():
        #checks answer with current room to validate
        case "go south":
            if rooms[current_room]['south']:
                action = rooms[current_room]['south']
        case "go east":
            if rooms[current_room]['east']:
                action = rooms[current_room]['east']
        case "go north":
            if rooms[current_room]['north']:
                action = rooms[current_room]['north']
        case "go west":
            if rooms[current_room]['west']:
                action = rooms[current_room]['west']
        case "get item":
            if rooms[current_room]['item']:
                action = "item"
        case _:
            action = 'error'
    return action

#Start Game Function
def start_game():
    #Start of Game
    get_room_information(current_room)
    get_user_input()
    #print("THIS IS CURRENT ACTION: " + current_action)


def main():
    show_instructions()
    current_answer = input("Ready? Type Start to begin.\n")
    if current_answer.lower().strip() == "start":
        setup_game()
        start_game()
    else:
        print("Cant even type start correctly? Try again.")
        main()

    #Main Game Loop
    while current_room != "Throne Room":
        get_room_information(current_room)
        get_user_input()

    #Player has entered Throne Room
    if current_room == "Throne Room":
        if len(current_inventory) == 6:
            print("You have defeated the King and earned the title of Dragonslayer. Game Over. Well done.")
        else:
            print("You have succumbed to the Dragon's appetite. You have died.")

#****************************************Main Function*********************************************#
main()
