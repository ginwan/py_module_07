from abc import ABC, abstractmethod


class Creature(ABC):
    def __init__(self, creature_name, creature_type) -> None:
        self.creature_name = creature_name
        self.creature_type = creature_type

    @abstractmethod
    def attack(self) -> str:
        pass

    def describe(self):
        return (f"{self.creature_name.capitalize()} "
                f"is a {self.creature_type.capitalize()} "
                "type Creature"
                )


class Flameling(Creature):
    def __init__(self, creature_name, creature_type) -> None:
        super().__init__(creature_name, creature_type)

    def attack(self) -> str:
        return "Flameling uses Ember!"


class Pyrodon(Creature):
    def __init__(self, creature_name, creature_type) -> None:
        super().__init__(creature_name, creature_type)

    def attack(self) -> str:
        return "Pyrodon uses Flamethrower!"


class Aquabub(Creature):
    def __init__(self, creature_name, creature_type) -> None:
        super().__init__(creature_name, creature_type)

    def attack(self) -> str:
        return "Aquabub uses Water Gun!"


class Torragon(Creature):
    def __init__(self, creature_name, creature_type) -> None:
        super().__init__(creature_name, creature_type)

    def attack(self) -> str:
        return "Torragon uses Hydro Pump!"
