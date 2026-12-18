class Plant:
    class Stats:
        def __init__(self) -> None:
            self._grow_calls = 0
            self._age_calls = 0
            self._show_calls = 0

        def record_growth(self) -> None:
            self._grow_calls += 1

        def record_age(self) -> None:
            self._age_calls += 1

        def record_show(self) -> None:
            self._show_calls += 1

        def show(self) -> None:
            print(
                f"Stats: {self._grow_calls} grow, "
                f"{self._age_calls} age, {self._show_calls} show"
            )

    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self._height = 0.0
        self._age = 0
        self._stats = self.Stats()
        self.set_height(height)
        self.set_age(age)

    @staticmethod
    def is_older_than_year(age: int) -> bool:
        return age > 365

    @classmethod
    def anonymous(cls) -> "Plant":
        return cls("Unknown plant", 0.0, 0)

    def set_height(self, height: float) -> bool:
        if height < 0:
            print(f"{self.name}: Error, height can't be negative")
            return False
        self._height = height
        return True

    def set_age(self, age: int) -> bool:
        if age < 0:
            print(f"{self.name}: Error, age can't be negative")
            return False
        self._age = age
        return True

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._age

    def show(self) -> None:
        self._stats.record_show()
        print(f"{self.name}: {self._height:.1f}cm, {self._age} days old")

    def grow(self, growth: float = 0.8) -> bool:
        self._stats.record_growth()
        return self.set_height(self._height + growth)

    def age(self, days: int = 1) -> bool:
        self._stats.record_age()
        return self.set_age(self._age + days)

    def show_stats(self) -> None:
        self._stats.show()


class Flower(Plant):
    def __init__(
        self,
        name: str,
        height: float,
        age: int,
        color: str = "unknown",
        blooming_status: bool = False,
    ) -> None:
        super().__init__(name, height, age)
        self.color = color
        self.blooming_status = blooming_status

    def bloom(self) -> None:
        self.blooming_status = True

    def show_blooming_status(self) -> None:
        if self.blooming_status:
            print(f"{self.name} is blooming beautifully!")
        else:
            print(f"{self.name} has not bloomed yet")

    def show(self) -> None:
        super().show()
        print(f"Color: {self.color}")
        self.show_blooming_status()


class Tree(Plant):
    class Stats(Plant.Stats):
        def __init__(self) -> None:
            super().__init__()
            self._shade_calls = 0

        def record_shade(self) -> None:
            self._shade_calls += 1

        def show(self) -> None:
            super().show()
            print(f"{self._shade_calls} shade")

    _stats: Stats

    def __init__(
        self, name: str, height: float, age: int, trunk_diameter: float = 0.0
    ) -> None:
        super().__init__(name, height, age)
        self.trunk_diameter = trunk_diameter

    def produce_shade(self) -> None:
        self._stats.record_shade()
        print(
            f"Tree {self.name} now produces a shade of "
            f"{self.get_height():.1f}cm long and "
            f"{self.trunk_diameter:.1f}cm wide."
        )

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter: {self.trunk_diameter:.1f}cm")


class Vegetable(Plant):
    def __init__(
        self,
        name: str,
        height: float,
        age: int,
        harvest_season: str = "unknown",
    ) -> None:
        super().__init__(name, height, age)
        self.harvest_season = harvest_season
        self.nutritional_value = 0

    def grow(self, growth: float = 0.8) -> bool:
        updated = super().grow(growth)
        if updated and growth > 0:
            self.nutritional_value += 1
        return updated

    def age(self, days: int = 1) -> bool:
        updated = super().age(days)
        if updated and days > 0:
            self.nutritional_value += 1
        return updated

    def show(self) -> None:
        super().show()
        print(f"Harvest season: {self.harvest_season}")
        print(f"Nutritional value: {self.nutritional_value}")


class Seed(Flower):
    def __init__(
        self,
        name: str,
        height: float,
        age: int,
        color: str = "unknown",
        blooming_status: bool = False,
    ) -> None:
        super().__init__(name, height, age, color, blooming_status)
        self.seed_count = 0

    def bloom(self, seeds: int = 0) -> None:
        super().bloom()
        self.seed_count = seeds

    def show(self) -> None:
        super().show()
        print(f"Seeds: {self.seed_count}")


def show_plant_stats(plant: Plant) -> None:
    print(f"[statistics for {plant.name}]")
    plant.show_stats()


if __name__ == "__main__":
    print("=== Garden statistics ===")
    print("=== Check year-old ===")
    for days in (30, 400):
        print(
            f"Is {days} days more than a year? -> "
            f"{Plant.is_older_than_year(days)}"
        )

    print("=== Flower ===")
    rose = Flower("Rose", 15.0, 10, "red")
    rose.show()
    show_plant_stats(rose)
    print("[asking the rose to grow and bloom]")
    rose.grow(8.0)
    rose.bloom()
    rose.show()
    show_plant_stats(rose)

    print("=== Tree ===")
    oak = Tree("Oak", 200.0, 365, 5.0)
    oak.show()
    show_plant_stats(oak)
    print("[asking the oak to produce shade]")
    oak.produce_shade()
    show_plant_stats(oak)

    print("=== Seed ===")
    sunflower = Seed("Sunflower", 80.0, 45, "yellow")
    sunflower.show()
    print("[making the sunflower grow, age and bloom]")
    sunflower.grow(30.0)
    sunflower.age(20)
    sunflower.bloom(42)
    sunflower.show()
    show_plant_stats(sunflower)

    print("=== Anonymous ===")
    unknown = Plant.anonymous()
    unknown.show()
    show_plant_stats(unknown)
