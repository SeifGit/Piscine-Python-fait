from ex1 import ( 
    CreatureFactory,
    HealingCreatureFactory,
    TransformCreatureFactory,
    HealCapability,
    TransformCapability
)

def test_healing(heal_factory: CreatureFactory) -> None:
    print("Testing Creature with healing capability")
    healing_base = heal_factory.create_base()
    healing_evolved = heal_factory.create_evolved()
    print("base:")
    print(healing_base.describe())
    print(healing_base.attack())
    print(healing_base.heal())
    print("evolved:")
    print(healing_evolved.describe())
    print(healing_evolved.attack())
    print(healing_evolved.heal())


def test_transform(transform_factory: CreatureFactory) -> None:
    print("Testing Creature with transform capability")
    transform_base = transform_factory.create_base()
    transform_evolved = transform_factory.create_evolved()
    print("base:")
    print(transform_base.describe())
    print(transform_base.attack())
    print(transform_base.transform())
    print(transform_base.attack())
    print(transform_base.revert())
    print("evolved:")
    print(transform_evolved.describe())
    print(transform_evolved.attack())
    print(transform_evolved.transform())
    print(transform_evolved.attack())
    print(transform_evolved.revert())

def main():
    heal_factory = HealingCreatureFactory()
    transform_factory = TransformCreatureFactory()
    test_healing(heal_factory)
    print()
    test_transform(transform_factory)

if __name__ == "__main__":
    main()