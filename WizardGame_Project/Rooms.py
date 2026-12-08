import random
def create_room():
    room_type = random.choice(types)
    adj_type = random.choice(adjectives)
    item_type = random.choice(items)
    adj2_type = random.choice(adj2)
    description = (f"""
    You find yourself in a {adj2_type} {adj_type} {room_type}...
    
    You can see a {item_type} in the distance...
    """)
    return description

types = ["cave", "tomb","graveyard","temple","dungeon","catacomb","lighthouse","gatehouse","aquarium","storeroom","cavern", "tunnel", "kitchen","house","lab","castle", "armory","large room", "hidden chamber","church","crypt"]
adjectives = ["ancient","creepy","spooky","dark","musty","brightly light","open","huge","beautiful","flooded"]
adj2 = ["dim", "large", "delicous", "funny", "scary", "destroyed", "melted"]
items = ["crumbling statue", "large chest", "misterious bag", "golden statue", "shiny gemstone", "cheezeburger", "wooden stick"]

