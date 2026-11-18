class GardenError(Exception):
    def __init__(self, message="error garden"):
        super().__init__(message)


class PlantError(GardenError):
    def __init__(self, message="error plant"):
        super().__init__(message)


class WaterError(GardenError):
    def __init__(self, message="error water"):
        super().__init__(message)


def water_plant(plant_name):
    if plant_name != plant_name.capitalize():
        raise PlantError(f"Invalid plant name to water: '{plant_name}'")
    print(f"Watering {plant_name}: [OK]")


def test_watering_system():
    print("Test valid plants...")
    try:
        water_plant("Tomato")
        water_plant("Lettuce")
        water_plant("Carrots")

    except PlantError as error:
        print(f"Caught PlantError: {error}")
    finally:
        print("Closing watering system\n")

    print("Test invalid plants...")
    print("Opening watering system")
    try:
        water_plant("Tomato")
        water_plant("lettuce")
    except PlantError as error:
        print(f" caught PlantError: {error}")
        print(".. ending tests and returning to main")
    finally:
        print("Closing watering system\n")

    print("Cleanup always happens,even with errors!")


if __name__ == "__main__":
    test_watering_system()
