from typing import Callable

# --- Sorts de base pour faire nos tests ---
def fireball(target: str, power: int) -> str:
    return f"Fireball hits {target} for {power} damage"

def heal(target: str, power: int) -> str:
    return f"Heal restores {target} for {power} HP"


# --- 1. Le Combinateur de Sorts ---
def spell_combiner(spell1: Callable, spell2: Callable) -> Callable:
    # On FABRIQUE un nouveau sort à l'intérieur
    def combined_spell(target: str, power: int) -> tuple:
        # Il lance le sort 1, puis le sort 2, et renvoie les deux résultats
        return (spell1(target, power), spell2(target, power))
    
    # On LIVRE le nouveau sort prêt à l'emploi (sans les parenthèses !)
    return combined_spell


# --- 2. L'Amplificateur de Puissance ---
def power_amplifier(base_spell: Callable, multiplier: int) -> Callable:
    def amplified_spell(target: str, power: int) -> str:
        # On multiplie la puissance AVANT de lancer le vrai sort
        new_power = power * multiplier
        return base_spell(target, new_power)
        
    return amplified_spell


# --- 3. Le Lanceur Conditionnel ---
def conditional_caster(condition: Callable, spell: Callable) -> Callable:
    def conditional_spell(target: str, power: int) -> str:
        # Si la condition est vraie (True), on lance le sort
        if condition(target, power):
            return spell(target, power)
        # Sinon, ça fait "pschiit"
        return 'Spell fizzled'
        
    return conditional_spell


# --- 4. La Séquence de Sorts ---
def spell_sequence(spells: list[Callable]) -> Callable:
    def sequence_spell(target: str, power: int) -> list:
        results = []
        for s in spells:
            results.append(s(target, power))
        return results
        
    return sequence_spell


# --- Zone de Test ---
def main() -> None:
    print("Testing spell combiner...")
    # Je fabrique le sort combiné
    my_combo = spell_combiner(fireball, heal)
    # Je le lance !
    result_combo = my_combo("Dragon", 10)
    print(f"Combined spell result: {result_combo[0]}, {result_combo[1]}")

    print("\nTesting power amplifier...")
    # Je fabrique le sort amplifié (x3)
    mega_fireball = power_amplifier(fireball, 3)
    # Je lance l'original puis l'amplifié pour comparer
    print(f"Original: {fireball('Goblin', 10)}")
    print(f"Amplified: {mega_fireball('Goblin', 10)}")

    print("\nTesting conditional caster...")
    # Petite fonction "condition" : il faut que le target soit "Ally"
    def is_ally(target: str, power: int) -> bool:
        return target == "Ally"
    
    smart_heal = conditional_caster(is_ally, heal)
    print(smart_heal("Ally", 50))    # Doit marcher
    print(smart_heal("Enemy", 50))   # Doit échouer (Spell fizzled)

    print("\nTesting spell sequence...")
    my_sequence = spell_sequence([fireball, heal, fireball])
    seq_results = my_sequence("Boss", 20)
    for res in seq_results:
        print(f"- {res}")

if __name__ == "__main__":
    main()