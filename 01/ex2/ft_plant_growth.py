class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self.height = height
        self.days_old = age

    def show(self) -> None:
        print(f"{self.name}: {self.height:.1f}cm, {self.days_old} days old")

    def grow(self, growth: float = 0.8) -> None:
        self.height += growth

    def age(self, days: int = 1) -> None:
        self.days_old += days


if __name__ == "__main__":
    rose = Plant("Rose", 25.0, 30)
    starting_height = rose.height

    print("=== Garden Plant Growth ===")
    rose.show()
    for day in range(1, 8):
        rose.grow()
        rose.age()
        print(f"=== Day {day} ===")
        rose.show()
    print(f"Growth this week: {rose.height - starting_height:.1f}cm")
