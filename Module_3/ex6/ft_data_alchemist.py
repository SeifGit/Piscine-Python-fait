import random


def main() -> None:
    print("=== Game Data Alchemist ===")

    players = ['Alice', 'bob', 'Charlie', 'dylan',
               'Emma', 'Gregory', 'john', 'kevin', 'Liam']

    print(f"Initial list of players: {players}")

    name_cap = [names.capitalize() for names in players]

    print(f"New list with all names capitalized: {name_cap}")

    only_cap = [names for names in players if names.istitle()]

    print(f"New list of capitalized names only: {only_cap}")

    score_dict = {name: random.randint(0, 1000) for name in name_cap}

    print(f"\nScore dict: {score_dict}")

    score_average = sum(score_dict.values()) / len(score_dict)

    print(f"Score average is {round(score_average, 2)}")

    higher_score = {name: value for name, value in score_dict.items()
                    if value > score_average}

    print(f"High scores: {higher_score}")


if __name__ == '__main__':
    main()
