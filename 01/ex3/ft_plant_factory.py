class Plant:
    def __init__(self, name, height, age):
        self.name = name
        self.height = height
        self.age = age

    def show(self):
        print(f"{self.name}: {self.height}cm, {self.age} days old")

    def grow(self, growth):
        self.height += growth

    def pass_days(self, days):
        self.age += days


if __name__ == "__main__":
    Rose = Plant("Rose", 25.0, 30)
    Oak = Plant("Oak", 200.0, 365)
    Cactus = Plant("Cactus", 5.0, 90)
    Sunflower = Plant("Sunflower", 80.0, 45)
    Fern = Plant("Fern", 15.0, 120)
    print(Rose.show())
