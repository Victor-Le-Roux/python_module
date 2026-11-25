import sys


def parse_inventory():
    inventory: dict[str, int] = {}
    for arg in sys.argv[1:]:
        parts = arg.split(":")
        if len(parts) != 2:
            print(f"Error - invalid parameter '{arg}'")
            continue
        name = parts[0]
        if name in inventory:
            print(f"Redundant item '{name}' - discarding")
            continue
        try:
            quantity = int(parts[1])
            inventory[name] = quantity
        except ValueError as e:
            print(f"Quantity error for '{name}' {e}")
            continue
    return inventory


def print_percentages(inventory: dict[str, int], total: int):
    for name in inventory.keys():
        percent = round(inventory[name] / total * 100, 1)
        print(f"Item {name} represents {percent}%")


def print_most_and_least(inventory: dict[str, int]):
    names = list(inventory.keys())
    most = names[0]
    least = names[0]
    for name in names:
        if inventory[name] > inventory[most]:
            most = name
        if inventory[name] < inventory[least]:
            least = name
    print(f"Item most abundant: {most} with quantity {inventory[most]}")
    print(f"Item least abundant: {least} with quantity {inventory[least]}")


def main():
    print("=== Inventory System Analysis ===")
    inventory = parse_inventory()
    print(f"Got inventory: {inventory}")
    print(f"Total quantity of the {len(inventory)} items:\
{sum(inventory.values())}")
    print_percentages(inventory, sum(inventory.values()))
    print_most_and_least(inventory)
    inventory.update({"magic_item": 1})


if __name__ == "__main__":
    main()
