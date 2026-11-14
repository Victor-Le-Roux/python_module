class Plant:
    def __init__(self, name, height, age):
        self.name = name
        self._height = 0.0
        self.set_height(height)
        self._age = 0
        self.set_age(age)

    def set_height(self, height: float):
        if height < 0:
            print(" Error, height can't be negative")
            return
        self._height = height

    def set_age(self, age: int):
        if age < 0:
            print("Age cant be negative")
            return
        self._age = age

    def show(self):
        print(f"{self.name}: {self._height}cm, {self._age} days old")

    def grow(self, growth):
        self._height += growth

    def pass_days(self, days):
        self._age += days


if __name__ == "__main__":
    Rose = Plant("Rose", 25.0, -30)
