import sys

def main():
    arguments = sys.argv[1:]
    inventaire = {}
    print("=== Inventory System Analysis ===")
    for arg in arguments:
        separateur_trouve = False
        index_sep = 0
        for char in arg:
            if char == ":":
                separateur_trouve = True
                break
            index_sep += 1
            
        if not separateur_trouve:
            print(f"Error - invalid parameter '{arg}'")
            continue
            
        nom = arg[:index_sep]
        val_str = arg[index_sep + 1:]
        
        if nom in inventaire:
            print(f"Redundant item '{nom}' - discarding")
            continue
            
        try:
            quantite = int(val_str)
            inventaire[nom] = quantite
        except ValueError as e:
            print(f"Quantity error for '{nom}': {e}")

    print(f"Got inventory: {inventaire}")
    clefs = list(inventaire.keys())
    print(f"Item list: {clefs}")
    total = sum(inventaire.values())
    print(f"Total quantity of the {len(inventaire)} items: {total}")
    
    for k in inventaire.keys():
        qte_actuelle = inventaire[k]
        pourcentage = round((qte_actuelle / total) * 100, 1)
        print(f"Item {k} represents {pourcentage}%")
        
    cle_max = ""
    val_max = 0
    cle_min = ""
    val_min = 0
    premier_passage = True
    
    for cle_tri in inventaire.keys():
        val_tri = inventaire[cle_tri]
        if premier_passage:
            cle_max = cle_tri
            val_max = val_tri
            cle_min = cle_tri
            val_min = val_tri
            premier_passage = False
        else:
            if val_tri > val_max:
                cle_max = cle_tri
                val_max = val_tri
            if val_tri < val_min:
                cle_min = cle_tri
                val_min = val_tri
                
    print(f"Item most abundant: {cle_max} with quantity {val_max}")
    print(f"Item least abundant: {cle_min} with quantity {val_min}")
    inventaire.update({"magic_item": 1})
    print(f"Updated inventory: {inventaire}")

if __name__ == "__main__":
    main()