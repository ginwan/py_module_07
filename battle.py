from ex0 import FlameFactory, AquaFactory


def test_factory(factory):
    base = factory.create_base()
    evolve = factory.create_evolved()

    print(base.describe())
    print(base.attack())

    print(evolve.describe())
    print(evolve.attack())


def creature_fight(fact1, fact2):
    flameling = fact1.create_base()
    aquabub = fact2.create_base()

    print(flameling.describe())
    print(" vs.")
    print(aquabub.describe())
    print(" fight!")
    print(flameling.attack())
    print(aquabub.attack())


def battle():
    print("Testing factory")
    test_factory(FlameFactory())

    print("\nTesting factory")
    test_factory(AquaFactory())

    print("\nTesting battle")
    creature_fight(FlameFactory(), AquaFactory())


if __name__ == "__main__":
    battle()
