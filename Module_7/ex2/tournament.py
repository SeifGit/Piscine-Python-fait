from ex2 import (
    CreatureFactory,
    FlameFactory,
    AquaFactory,
    HealingCreatureFactory,
    TransformCreatureFactory,
    BattleStrategy,
    NormalStrategy,
    AggressiveStrategy,
    DefensiveStrategy,
    VoltFactory
)


def battle(oponents: list[tuple[CreatureFactory, BattleStrategy]]) -> None:
    print("*** Tournament ***")
    print(f"{len(oponents)} opponents involved\n")
    try:
        for i in range(len(oponents)):
            for j in range(i + 1, len(oponents)):

                factory1, strat1 = oponents[i]
                factory2, strat2 = oponents[j]

                creature1 = factory1.create_base()
                creature2 = factory2.create_base()

                print("\n* Battle *")
                print(creature1.describe())
                print(" vs.")
                print(creature2.describe())
                print(" now fight!")
                strat1.act(creature1)
                strat2.act(creature2)

    except ValueError as e:
        print(e)


def main() -> None:
    flame = FlameFactory()
    aqua = AquaFactory()
    heal = HealingCreatureFactory()
    transform = TransformCreatureFactory()
    volt = VoltFactory()

    normal_strat = NormalStrategy()
    agro_strat = AggressiveStrategy()
    def_strat = DefensiveStrategy()

    print("Tournament 0 (basic)")
    print("[(Flameling+Normal), (Healing+Defensive)]")
    battle([(flame, normal_strat), (heal, def_strat)])

    print("\nTournament 1 (error)")
    print("[(Aquabub+Defensive), (Healing+Defensive)]")
    battle([(aqua, def_strat), (heal, def_strat)])

    print("\nTournament 2 (multiple)")
    print("[(Aquabub+Normal), (Healing+Defensive),"
          "(Transform+Aggressive), (Flameling+Normal), (Voltiger,Aggressive)]")

    battle([(aqua, normal_strat),
            (heal, def_strat),
            (transform, agro_strat),
            (flame, normal_strat),
            (volt, agro_strat)])


if __name__ == "__main__":
    main()
