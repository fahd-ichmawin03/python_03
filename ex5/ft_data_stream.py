import random
from typing import Generator

def gen_event() -> Generator:
    joueurs = ["alice", "bob", "charlie", "dylan"]
    actions = ["move", "eat", "sleep", "grab", "run", "swim", "climb", "release", "use"]
    while True:
        p = random.choice(joueurs)
        a = random.choice(actions)
        yield (p, a)

def consume_event(liste_evenements: list) -> Generator:
    while len(liste_evenements) > 0:
        index = random.randint(0, len(liste_evenements) - 1)
        cible = liste_evenements[index]
        liste_evenements[:] = liste_evenements[:index] + liste_evenements[index+1:]
        yield cible

def main():
    print("=== Game Data Stream Processor ===")
    
    generateur = gen_event()
    
    compteur = 0
    while compteur < 1000:
        ev = next(generateur)
        print(f"Event {compteur}: Player {ev[0]} did action {ev[1]}")
        compteur += 1
    
    dix_evenements = []
    while len(dix_evenements) < 10:
        dix_evenements = dix_evenements + [next(generateur)]
    
    print(f"Built list of 10 events: {dix_evenements}")
    
    for evenement_recupere in consume_event(dix_evenements):
        print(f"Got event from list: {evenement_recupere}")
        print(f"Remains in list: {dix_evenements}")

if __name__ == "__main__":
    main()