import math

def get_player_pos() -> tuple:
    while True:
        entree = input("Enter new coordinates as floats in format 'x,y,z': ")
        parties = entree.split(",")
        if len(parties) != 3:
            print("Invalid syntax")
            continue
        try:
            x = float(parties[0])
            y = float(parties[1])
            z = float(parties[2])
            return (x, y, z)
        except ValueError as e:
            for p in parties:
                try:
                    float(p)
                except:
                    print(f"Error on parameter '{p}': {e}")
            continue

def main():
    print("=== Game Coordinate System ===")
    print("Get a first set of coordinates")
    pos1 = get_player_pos()
    print(f"Got a first tuple: {pos1}")
    print(f"It includes: X={pos1[0]}, Y={pos1[1]}, Z={pos1[2]}")
    dist1 = math.sqrt(pos1[0]**2 + pos1[1]**2 + pos1[2]**2)
    print(f"Distance to center: {round(dist1, 4)}")
    print("Get a second set of coordinates")
    pos2 = get_player_pos()
    dist2 = math.sqrt((pos2[0] - pos1[0])**2 + (pos2[1] - pos1[1])**2 + (pos2[2] - pos1[2])**2)
    print(f"Distance between the 2 sets of coordinates: {round(dist2, 4)}")

if __name__ == "__main__":
    main()