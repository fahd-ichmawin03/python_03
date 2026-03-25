import random

def gen_player_achievements() -> set:
    liste_complete = [
        "Crafting Genius", "World Savior", "Master Explorer", 
        "Collector Supreme", "Untouchable", "Boss Slayer", 
        "Strategist", "Unstoppable", "Speed Runner", 
        "Survivor", "Treasure Hunter", "First Steps", 
        "Sharp Mind", "Hidden Path Finder"
    ]
    nombre = random.randint(5, 9)
    selection = random.sample(liste_complete, nombre)
    return set(selection)

def main():
    print("=== Achievement Tracker System ===")
    alice = gen_player_achievements()
    bob = gen_player_achievements()
    charlie = gen_player_achievements()
    dylan = gen_player_achievements()
    
    print(f"Player Alice: {alice}")
    print(f"Player Bob: {bob}")
    print(f"Player Charlie: {charlie}")
    print(f"Player Dylan: {dylan}")
    
    tous_obtenus = alice.union(bob, charlie, dylan)
    print(f"\nAll distinct achievements: {tous_obtenus}")
    
    communs = alice.intersection(bob, charlie, dylan)
    print(f"Common achievements: {communs}")
    
    print(f"Only Alice has: {alice.difference(bob.union(charlie, dylan))}")
    print(f"Only Bob has: {bob.difference(alice.union(charlie, dylan))}")
    print(f"Only Charlie has: {charlie.difference(alice.union(bob, dylan))}")
    print(f"Only Dylan has: {dylan.difference(alice.union(bob, charlie))}")
    
    master_list = set([
        "Crafting Genius", "World Savior", "Master Explorer", 
        "Collector Supreme", "Untouchable", "Boss Slayer", 
        "Strategist", "Unstoppable", "Speed Runner", 
        "Survivor", "Treasure Hunter", "First Steps", 
        "Sharp Mind", "Hidden Path Finder"
    ])
    
    print(f"Alice is missing: {master_list.difference(alice)}")
    print(f"Bob is missing: {master_list.difference(bob)}")
    print(f"Charlie is missing: {master_list.difference(charlie)}")
    print(f"Dylan is missing: {master_list.difference(dylan)}")

if __name__ == "__main__":
    main()