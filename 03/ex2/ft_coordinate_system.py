import math


def get_player_pos() -> tuple[float, float, float]:
    while True:
        line = input("Enter new coordinates as floats in format 'x,y,z': ")
        try:
            x_text, y_text, z_text = line.split(",", 3)
        except ValueError:
            print("Invalid syntax")
            continue

        coordinates: list[float] = []
        for value in (x_text, y_text, z_text):
            try:
                coordinates.append(float(value))
            except ValueError as error:
                print(f"Error on parameter '{value.strip()}': {error}")
                break
        else:
            x, y, z = coordinates
            return x, y, z


def distance_between(
    first: tuple[float, float, float],
    second: tuple[float, float, float],
) -> float:
    dx = second[0] - first[0]
    dy = second[1] - first[1]
    dz = second[2] - first[2]
    return math.sqrt(dx * dx + dy * dy + dz * dz)


def main() -> None:
    print("=== Game Coordinate System ===")
    try:
        print("Get a first set of coordinates")
        first = get_player_pos()
        print(f"Got a first tuple: {first}")
        x, y, z = first
        print(f"It includes: X={x}, Y={y}, Z={z}")
        center = distance_between(first, (0.0, 0.0, 0.0))
        print(f"Distance to center: {round(center, 4)}")

        print("Get a second set of coordinates")
        second = get_player_pos()
        distance = distance_between(first, second)
        print(f"Distance between the 2 sets of coordinates: "
              f"{round(distance, 4)}")
    except EOFError:
        print("\nNo more coordinate input.")


if __name__ == "__main__":
    main()
