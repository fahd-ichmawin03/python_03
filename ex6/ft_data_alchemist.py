import random

def main():
    joueurs = ['Alice', 'bob', 'Charlie', 'dylan', 'Emma', 'Gregory', 'john', 'kevin', 'Liam']
    print(f"Initial list of players: {joueurs}")

    tous_capitalises = [nom.capitalize() for nom in joueurs]
    print(f"New list with all names capitalized: {tous_capitalises}")

    deja_majuscules = [nom for nom in joueurs if 'A' <= nom[0] <= 'Z']
    print(f"New list of capitalized names only: {deja_majuscules}")

    scores = {nom: random.randint(1, 1000) for nom in tous_capitalises}
    print(f"Score dict: {scores}")

    liste_valeurs = [scores[cle] for cle in scores]
    moyenne = sum(liste_valeurs) / len(scores)
    print(f"Score average is {round(moyenne, 2)}")

    hauts_scores = {k: scores[k] for k in scores if scores[k] > moyenne}
    print(f"High scores: {hauts_scores}")

if __name__ == "__main__":
    main()