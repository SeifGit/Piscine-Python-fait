import random

achievements = [
        'Crafting Genius',
        'Strategist',
        'World Savior',
        'Speed Runner',
        'Boss Slayer',
        'Treasure Hunter',
        'Unstoppable',
        'First Steps',
        'Collector Supreme',
        'Untouchable',
        'Master Explorer'
        ]


def gen_player_achievements() -> set[str]:
    random_nb = random.randint(4, 10)

    unique_list = random.sample(achievements, random_nb)

    return set(unique_list)


def main() -> None:
    alice = gen_player_achievements()
    bob = gen_player_achievements()
    charlie = gen_player_achievements()
    dylan = gen_player_achievements()

    print("=== Achievement Tracker System ===")
    print(f"Player Alice: {alice}")
    print(f"Player Bob: {bob}")
    print(f"Player Charlie: {charlie}")
    print(f"Player Dylan: {dylan}")

    print(f"All distinct achievements: {alice | bob | charlie | dylan}")

    print(f"Common achievements: {alice & bob & charlie & dylan}")
    print(f"Only Alice has: {alice-bob-charlie-dylan}")
    print(f"Only Bob has: {bob-alice-charlie-dylan}")
    print(f"Only Charlie has: {charlie-bob-alice-dylan}")
    print(f"Only Dylan has: {dylan-bob-charlie-alice}")

    all_achievement = set(achievements)

    print(f"Alice is missing: {all_achievement - alice}")
    print(f"Bob is missing: {all_achievement - bob}")
    print(f"Charlie is missing: {all_achievement - charlie}")
    print(f"Dylan is missing: {all_achievement - dylan}")


if __name__ == '__main__':
    main()
