from Rooms import *
from random import *
print("""┏┓┏┓┏┓╋╋╋╋╋╋╋╋╋╋╋┏┓┏━━━┓╋╋╋╋╋╋╋╋┏┓
┃┃┃┃┃┃╋╋╋╋╋╋╋╋╋╋╋┃┃┃┏━┓┃╋╋╋╋╋╋╋┏┛┗┓
┃┃┃┃┃┣┳━━━┳━━┳━┳━┛┃┃┃╋┃┣┓┏┳━━┳━┻┓┏┛
┃┗┛┗┛┣╋━━┃┃┏┓┃┏┫┏┓┃┃┃╋┃┃┃┃┃┃━┫━━┫┃
┗┓┏┓┏┫┃┃━━┫┏┓┃┃┃┗┛┃┃┗━┛┃┗┛┃┃━╋━━┃┗┓
╋┗┛┗┛┗┻━━━┻┛┗┻┛┗━━┛┗━━┓┣━━┻━━┻━━┻━┛
╋╋╋╋╋╋╋╋╋╋╋╋╋╋╋╋╋╋╋╋╋╋┗┛""")
def line():
    print("-----------------------")

def search():
    luck = randint(0,4)
    if luck == 0:
        print("You hear a click and an arrow flies toward you! -10 Health!")
        player["health"] -= 10
    elif luck == 1:
        get_loot()
    elif luck == 2:
        print("You came out of the room empty handed! +5 nothing!")
    elif luck == 3 or luck == 4:
        print("You have been attacked!")
        start_combat()
        
def get_loot():
    luck = randint(0,3)
    if luck < 3:
        loot = randint(100, 1000)
        print(f"You found {loot} gold!")
        player["gold"] += loot
    else:
        print("You found a health potion! +10 Health")
        player["health"] += 10

def stats():
    print(f"""
    {player["name"]} Stats:
    Health: {player["health"]}
    Potions: {player["potions"]}
    Gold: {player["gold"]}
    """)
def heal():
    if player["potions"] > 0:
        player["potions"] -= 1
        player["health"] += 10
        print("Used a potion! +10 Health!")
    else:
        print("Oh No! You dont have any potions left!")
    
def start_combat():
    creatures = ["Ogre", "Troll", "Orc", "Goblin", "Skeleton", "Raging Spirit", "Zombie"]
    enemy = choice(creatures)
    print(f"A {enemy} has started a battle!")
    enemy_health = randint(1,3)
    while enemy_health > 0:
        attack = randint(0,3)
        if attack > 0:
            print(f"You strike back against the {enemy} dealing {attack} damage!")
            enemy_health -= attack
        elif attack == 0:
            print("You Missed your attack! -10 Health")
            player["health"] -= 10
            
        if player["health"] >= 0:
            print("You defeated the enemy! +100 Gold!")
            player["gold"] += 100
            return
        else:
            print(f"You were defeated by the {enemy}!")
       
        
    print("You defeated the enemy! +100 Gold!")
    player["gold"] += 100
            
    
    
def getinput():
    line()
    print("Actions")
    line()
    for choice in choices:
        print(choice)
    player_choice = input("What do you want to do? ").strip().lower()
    return player_choice
player = {
    "health": 100,
    "potions": 3,
    "gold": 0
}

player["name"] = input("What is your name, adventurer? ")
print(f"Greetings {player['name']}")
print("Explore rooms and collect as much gold as you can before your health runs out!")

choices = [
    "move on", "search", "heal", "quit"
]

while True:
    line()
    stats()
    room = create_room()
    print(room)
    action = getinput()
    if action == "quit":
        break
    elif action == "move on":
        print("You continue on to the next area...")
    elif action == "search":
        print("You searched the room...")
        search()
    elif action == "heal":
        heal()
    
    line()
    print(f"You decided to {action}")
    input("Press Enter To Continue")
print("Game Over!")
