"""
CMPS 6100  Lab 3
Author: Morgan Lyon
"""

## Add any imports here
import random
rooms = []
descriptions = []
exits = []
##
map = "nola-bar-crawl.txt"
f = open(map)
for line in f:
    line = line.strip()
    if (line[0] == "#"):
        continue
    tokens = line.split(":")
    if(len(tokens) == 3):
        name = tokens[1].strip()
        rooms.append(name)
        description = tokens[2].strip()
        descriptions.append(description)
    
    elif(len(tokens) == 5):
        tokens = line.split(":")
        west = int(tokens[1].strip())
        north = int(tokens[2].strip())
        east = int(tokens[3].strip())
        south = int(tokens[4].strip())
        exits.append([west, north, east, south])
f.close()

player_room = 0

portkey_room = random.choice([i for i in range(len(rooms)) if i != 0])
ghost_room = random.choice([i for i in range(len(rooms)) if i not in (0, portkey_room)])

print("You are in {}".format(rooms[player_room]))
print("{}".format(descriptions[player_room]))

DIRECTIONS = ["W", "N", "E", "S"]

def show_room_and_exits(current_room, exits, rooms, descriptions, discovered):
    print("\nYou are in {}".format(rooms[current_room]))
    print(descriptions[current_room])

    room_exits = exits[current_room]
    available = {d: r for d, r in zip(DIRECTIONS, room_exits) if r != -1}

    print("Available exits:")
    for d, r in available.items():
        if r in discovered:
            print("{} → {}".format(d, rooms[r]))
        else:
            print("{} → Unknown".format(d))

def ask_for_exit(current_room, exits, rooms, descriptions, discovered):
    show_room_and_exits(current_room, exits, rooms, descriptions, discovered)
    room_exits = exits[current_room]
    available = {d: r for d, r in zip(DIRECTIONS, room_exits) if r != -1}
    while True:
        choice = input("Which direction do you want to go? (W/N/E/S or Q to quit): ").strip().upper()
        if choice in ("Q", "QUIT"):
            print("Goodbye!")
            raise SystemExit
        if choice in available:
            return available[choice]
        print("Invalid choice. Pick one of: {}".format(", ".join(available.keys())))

def move_ghost(ghost_room, exits):
    neighbors = [r for r in exits[ghost_room] if r != -1]
    if not neighbors:
        return ghost_room 
    return random.choice(neighbors)

player_max = 20
ghost_max = 16
ghost_damage = 8
ghost_damage_variance = 4  

def combat_loop():
    player_health = player_max
    ghost_health = ghost_max

    print("\nA spooky ghost appears, its time to fight for your right to partyyyy!")
    print("Your Health: {}   Ghost Health: {}".format(player_health, ghost_health))

    while player_health > 0 and ghost_health > 0:
        print("\nChoose your action:")
        print("  1) Shot of Moonshine (deal 11 dmg, hurt self 3)")
        print("  2) Grenade (deal 8 dmg)")
        print("  3) Bloody Mary (heal 9 hp)")

        choice = input("> ").strip()
        if choice == "1":
            ghost_health -= 11
            player_health -= 3
            print("You take a shot of moonshine and lunge at the ghost with a fist! Ghost Health: {} | You hurt yourself (-3). Your Health: {}".format(max(0, ghost_health), max(0, player_health)))
        elif choice == "2":
            ghost_health -= 8
            print("You threw a grenade at the ghost! Ghost Health: {}".format(max(0, ghost_health)))
        elif choice == "3":
            player_health = min(player_max, player_health + 9)
            print("You drink a bloody mary with special healing powers! Your Health: {}".format(player_health))
        else:
            print("Invalid choice. Pick 1, 2, or 3.")
            continue
        if ghost_health <= 0:
            print("\nYou defeated the ghost! Now find the portkey!")
            return True  

        if random.choice([True, False]): 
            dmg = random.randint(8, 12)
            player_health -= dmg
            print("The ghost attacks and deals {} damage! Your Health: {}"
                  .format(dmg, max(0, player_health)))
        else:
            heal = random.randint(8, 12)
            ghost_health = min(ghost_max, ghost_health + heal)
            print("The ghost heals itself for {}! Ghost Health: {}"
                  .format(heal, ghost_health))

        if player_health <= 0:
            print("\nYou've been slain... Game over.")
            return False 

player_room = 0
discovered = {player_room}
ghost_defeated = False  

while True:
    next_room = ask_for_exit(player_room, exits, rooms, descriptions, discovered)
    player_room = next_room
    discovered.add(player_room)

    if player_room == portkey_room:
        if not ghost_defeated:
            print("\nYou found the portkey in {}... but a spooky ghost forms!".format(rooms[player_room]))
            ghost_room = player_room 
            won = combat_loop()
            if not won:
                break  
            ghost_defeated = True
            print("\nThe ghost is slain, the portkey appears in your hand. You win!")
            break
        else:
            print("\nYou found the portkey in {}! They give you a free drink and you contemplate repeating this excursion".format(rooms[player_room]))
            break

    if not ghost_defeated and player_room == ghost_room:
        won = combat_loop()
        if not won:
            break  
        ghost_defeated = True
        ghost_room = -1 
        continue

    if not ghost_defeated:
        ghost_room = move_ghost(ghost_room, exits)