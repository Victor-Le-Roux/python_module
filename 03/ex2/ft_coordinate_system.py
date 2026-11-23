import math


class Player:
    def __init__(self):
        self.x = 0.0
        self.y = 0.0
        self.z = 0.0
        self.set_coordinate()

    def set_coordinate(self):
        try:
            self.x = float(input("x coordinate "))
            self.y = float(input("y coordinate "))
            self.z = float(input("z coordinate "))
        except ValueError as e:
            print(f"Enter new coordinates as floats in format \
'x,y,z': {e}")
            self.set_coordinate()

    def print_distance_center(self):
        print(f"It includes: X={self.x}, Y={self.y}, Z={self.z}")
        distance = math.sqrt((self.x-0)**2 + (self.y-0)**2 + (self.z-0)**2)
        print(f"Distance to center: {round(distance, 4)}")

    def print_distance_to(self, other):
        distance = math.sqrt(
            (other.x - self.x) ** 2
            + (other.y - self.y) ** 2
            + (other.z - self.z) ** 2
        )
        print(f"Distance between the 2 sets of coordinates: {round(distance,4)}")


def get_player_pos():
    print("=== Game Coordinate System ===\n")
    print("Get a first set of coordinates")
    First_player = Player()
    print(f"Got a first tuple:({First_player.x},{First_player.y},\
{First_player.z})")
    First_player.print_distance_center()
    print("\nGet a second set of coordinates")
    Second_player = Player()
    Second_player.print_distance_to(First_player)


if __name__ == "__main__":
    get_player_pos()
