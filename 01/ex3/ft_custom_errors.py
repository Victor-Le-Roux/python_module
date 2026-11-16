class Plant:
    def __init__(self, name, height, age):
        self.name = name
        self.height = height
        self.age = age

    def show(self):
        print(f"{self.name}: {self.height}cm, {self.age} days old")

    def grow(self, growth):
        self.height = round(self.height + growth, 1)

    def pass_days(self, days):
        self.age += days

