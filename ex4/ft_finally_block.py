class PlantError(Exception):
    def __init__(self, message):
        self.message = message
        super().__init__(self.message)


def water_plant(plant_name):
    if plant_name == plant_name.capitalize():
        print(f"Watering {plant_name}:  [OK]")
    else:
        raise PlantError(f"Invalid plant name to water:  '{plant_name}'")


def test_watering_system(plants):
    try:
        print("Opening watering system")
        for plant_name in plants:
            water_plant(plant_name)
    except PlantError as error:
        print(f"Caught PlantError:  {error}")
        print("..  ending tests and returning to main")
        return
    finally:
        print("Closing watering system")


def main():
    print("=== Garden Watering System ===\n")

    print("Testing valid plants...")
    test_watering_system(["Tomato", "Lettuce", "Carrots"])

    print("\nTesting invalid plants...")
    test_watering_system(["Tomato", "lettuce", "Carrots"])

    print("\nCleanup always happens, even with errors!")


if __name__ == "__main__":
    main()
