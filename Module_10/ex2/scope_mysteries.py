from typing import Callable, Any

# --- 1. Le Compteur de Mages ---
def mage_counter() -> Callable:
    # Voici la variable qui va aller dans le "sac à dos"
    count = 0
    
    def counter() -> int:
        # nonlocal indique à Python de modifier le 'count' du sac à dos
        nonlocal count
        count += 1
        return count
        
    return counter


# --- 2. L'Accumulateur de Puissance ---
def spell_accumulator(initial_power: int) -> Callable:
    total_power = initial_power
    
    def accumulator(power_to_add: int) -> int:
        nonlocal total_power
        total_power += power_to_add
        return total_power
        
    return accumulator


# --- 3. L'Usine d'Enchantements ---
def enchantment_factory(enchantment_type: str) -> Callable:
    # Pas besoin de nonlocal ici, car on fait juste "lire" enchantment_type, on ne le modifie pas
    def enchant(item_name: str) -> str:
        return f"{enchantment_type} {item_name}"
        
    return enchant


# --- 4. Le Coffre-Fort Mémoriel ---
def memory_vault() -> dict[str, Callable]:
    # Le coffre-fort secret (qui sera dans le sac à dos)
    vault = {}
    
    def store(key: str, value: Any) -> None:
        # Modifier un dictionnaire ne nécessite pas 'nonlocal'
        vault[key] = value
        
    def recall(key: str) -> Any:
        # .get() permet de renvoyer une valeur par défaut si la clé n'existe pas
        return vault.get(key, "Memory not found")
        
    # On renvoie un dictionnaire contenant nos deux fonctions !
    return {'store': store, 'recall': recall}


# --- Zone de Test ---
def main() -> None:
    print("Testing mage counter...")
    # On crée deux compteurs différents (chacun a son propre sac à dos indépendant !)
    counter_a = mage_counter()
    counter_b = mage_counter()
    print(f"counter_a call 1: {counter_a()}") # 1
    print(f"counter_a call 2: {counter_a()}") # 2
    print(f"counter_b call 1: {counter_b()}") # 1

    print("\nTesting spell accumulator...")
    my_accum = spell_accumulator(100)
    print(f"Base 100, add 20: {my_accum(20)}") # 120
    print(f"Base 100, add 30: {my_accum(30)}") # 150

    print("\nTesting enchantment factory...")
    fire_enchant = enchantment_factory("Flaming")
    ice_enchant = enchantment_factory("Frozen")
    print(fire_enchant("Sword"))
    print(ice_enchant("Shield"))

    print("\nTesting memory vault...")
    my_vault = memory_vault()
    # On utilise les fonctions rangées dans le dictionnaire
    print("Store 'secret' = 42")
    my_vault['store']('secret', 42)
    print(f"Recall 'secret' : {my_vault['recall']('secret')}")
    print(f"Recall 'unknown' : {my_vault['recall']('unknown')}")

if __name__ == "__main__":
    main()