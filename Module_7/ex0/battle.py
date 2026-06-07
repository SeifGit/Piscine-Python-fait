from ex0 import CreatureFactory, FlameFactory, AquaFactory, VoltFactory


def verifie_factory(factory: CreatureFactory) -> None:
    print("Testing factory")
    base_factory = factory.create_base()
    evolved_factory = factory.create_evolved()

    print(base_factory.describe())
    print(base_factory.attack())
    print(evolved_factory.describe())
    print(evolved_factory.attack())


def battle_creatures(factory1: CreatureFactory,
                     factory2: CreatureFactory) -> None:
    print("Testing battle")
    creature1 = factory1.create_base()
    creature2 = factory2.create_base()

    print(creature1.describe())
    print("vs.")
    print(creature2.describe())
    print("fight!")
    print(creature1.attack())
    print(creature2.attack())


def main() -> None:
    flame_creature = FlameFactory()
    aqua_creature = AquaFactory()
    volt_creature = VoltFactory()
    verifie_factory(flame_creature)
    print()
    verifie_factory(aqua_creature)
    print()
    battle_creatures(flame_creature, aqua_creature)
    print()
    verifie_factory(volt_creature)
    print()
    battle_creatures(aqua_creature, volt_creature)


if __name__ == "__main__":
    main()
