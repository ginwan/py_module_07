from ex0 import FlameFactory, AquaFactory
from ex1 import HealingCreatureFactory, TransformCreatureFactory
from ex2 import (
    NormalStrategy,
    AggressiveStrategy,
    DefensiveStrategy,
    CreatureError
)


def battle(opponents):
    print("*** Tournament ***")
    print(f"{len(opponents)} opponents involved")
    for i in range(0, len(opponents)):
        for j in range(i + 1, len(opponents)):
            factory1, strategy1 = opponents[i]
            factory2, strategy2 = opponents[j]
            creature1 = factory1.create_base()
            creature2 = factory2.create_base()
            print("\n* Battle *")
            print(creature1.describe())
            print(" vs.")
            print(creature2.describe())
            print(" now fight!")
            strategy1.act(creature1)
            strategy2.act(creature2)


def tournament():
    flameling = FlameFactory()
    aquabub = AquaFactory()
    healing = HealingCreatureFactory()
    transform = TransformCreatureFactory()

    normal = NormalStrategy()
    aggressive = AggressiveStrategy()
    defensive = DefensiveStrategy()

    print("Tournament 0 (basic)")
    print("[ (Flameling+Normal), (Healing+Defensive) ]")
    battle([(flameling, normal), (healing, defensive)])

    print("\nTournament 1 (error)")
    print("[ (Flameling+Aggressive), (Healing+Defensive) ]")
    try:
        battle([(flameling, aggressive), (healing, defensive)])
    except CreatureError as e:
        print(f"Battle error, aborting tournament: {e}")

    print("\nTournament 2 (multiple)")
    print("[ (Aquabub+Normal), (Healing+Defensive), (Transform+Aggressive) ]")
    battle([
        (aquabub, normal),
        (healing, defensive),
        (transform, aggressive)
    ])


if __name__ == "__main__":
    tournament()
