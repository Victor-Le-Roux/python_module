class Plant:

    def __init__(self, name, height, age, metric):
        self.name = name
        self.height = height
        self.age = age
        self.metric = metric


if __name__ == "__main__":
    petite_plante = Plant("redouanne", 187, 25, "years")
    print(f"Plant: {petite_plante.name}")
    print(f"Height: {petite_plante.height} cm")
    print(f"Age: {petite_plante.age} {petite_plante.metric}")
    print(f"{petite_plante.name}")
