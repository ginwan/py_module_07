from ex1 import HealingCreatureFactory, TransformCreatureFactory


def healing_factory(factory):
    base = factory.create_base()
    evolved = factory.create_evolved()

    print(" base:")
    print(base.describe())
    print(base.attack())
    print(base.heal())

    print(" evolve:")
    print(evolved.describe())
    print(evolved.attack())
    print(evolved.heal())


def transformed_factory(factory):
    base = factory.create_base()
    evolved = factory.create_evolved()

    print(" base:")
    print(base.describe())
    print(base.attack())
    print(base.transform())
    print(base.attack())
    print(base.revert())

    print(" evolved:")
    print(evolved.describe())
    print(evolved.attack())
    print(evolved.transform())
    print(evolved.attack())
    print(evolved.revert())


def capacitor():
    print("Testing Creature with healing capability")
    healing_factory(HealingCreatureFactory())

    print("\nTesting Creature with transform capability")
    transformed_factory(TransformCreatureFactory())


if __name__ == "__main__":
    capacitor()
