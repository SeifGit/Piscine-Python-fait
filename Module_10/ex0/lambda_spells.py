def artifact_sorter(artifacts: list[dict]) -> list[dict]:
    # sorted() prend la liste. 
    # key=lambda x: x['power'] dit au Juge de regarder la clé 'power' de chaque dictionnaire 'x'.
    # reverse=True permet de trier par ordre décroissant (du plus puissant au moins puissant).
    return sorted(artifacts, key=lambda x: x['power'], reverse=True)

def power_filter(mages: list[dict], min_power: int) -> list[dict]:
    # filter() agit comme un vigile. 
    # La lambda renvoie True (et garde le mage 'x') SI son 'power' est >= à min_power.
    # On englobe le tout dans list() pour transformer le résultat brut en vraie liste lisible.
    return list(filter(lambda x: x['power'] >= min_power, mages))

def spell_transformer(spells: list[str]) -> list[str]:
    # map() est notre usine. 
    # Il prend chaque sort 'x' de la liste 'spells' et lui colle "* " au début et " *" à la fin.
    return list(map(lambda x: f"* {x} *", spells))

def mage_stats(mages: list[dict]) -> dict:
    # Si la liste est vide, on renvoie des stats vides pour éviter les erreurs
    if not mages:
        return {'max_power': 0, 'min_power': 0, 'avg_power': 0.0}

    # max() et min() fonctionnent exactement comme sorted() avec un paramètre 'key'
    # On leur donne une lambda pour leur dire : "Cherche la valeur maximale/minimale de la clé 'power'"
    # Attention: max() renvoie le dictionnaire (le mage) entier, donc on ajoute ['power'] à la fin pour extraire juste le chiffre.
    max_p = max(mages, key=lambda x: x['power'])['power']
    min_p = min(mages, key=lambda x: x['power'])['power']
    

    total_power = sum(map(lambda x: x['power'], mages))
    avg_p = round(total_power / len(mages), 2)
    
    return {
        'max_power': max_p,
        'min_power': min_p,
        'avg_power': avg_p
    }

def main() -> None:
    artifacts = [
        {'name': 'Crystal Orb', 'power': 85, 'type': 'focus'},
        {'name': 'Fire Staff', 'power': 92, 'type': 'weapon'}
    ]
    
    spells = ["fireball", "heal", "shield"]
    
    mages = [
        {'name': 'Alex', 'power': 100, 'element': 'fire'},
        {'name': 'Jordan', 'power': 50, 'element': 'water'},
        {'name': 'Riley', 'power': 120, 'element': 'earth'}
    ]

    print("Testing artifact sorter...")
    sorted_arts = artifact_sorter(artifacts)
  
    print(f"{sorted_arts[0]['name']} ({sorted_arts[0]['power']} power) comes before {sorted_arts[1]['name']} ({sorted_arts[1]['power']} power)\n")

    print("Testing spell transformer...")
    transformed_spells = spell_transformer(spells)
    for spell in transformed_spells:
        print(spell)
    print()

    print("Testing power filter (min_power = 90)...")
    strong_mages = power_filter(mages, 90)
    for mage in strong_mages:
        print(f"- {mage['name']} ({mage['power']})")
    print()

    print("Testing mage stats...")
    stats = mage_stats(mages)
    print(f"Stats: {stats}")

if __name__ == "__main__":
    main()