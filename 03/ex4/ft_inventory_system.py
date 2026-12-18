import sys


def parse_inventory() -> dict[str, int]:
    inventory: dict[str, int] = {}
    for arg in sys.argv[1:]:
        parts = arg.split(":", 2)
        if len(parts) != 2 or not parts[0] or parts[0] != parts[0].strip():
            print(f"Error - invalid parameter '{arg}'")
            continue

        name, quantity_text = parts
        if name in inventory:
            print(f"Redundant item '{name}' - discarding")
            continue
        try:
            quantity = int(quantity_text)
        except ValueError as error:
            print(f"Quantity error for '{name}': {error}")
            continue
        if not quantity_text.isdecimal():
            print(f"Quantity error for '{name}': expected a nonnegative "
                  "integer written in decimal digits")
            continue
        inventory[name] = quantity
    return inventory


def print_percentages(inventory: dict[str, int], total: int) -> None:
    for name in inventory:
        percent = round(inventory[name] / total * 100, 1) if total else 0.0
        print(f"Item {name} represents {percent}%")


def print_most_and_least(inventory: dict[str, int]) -> None:
    most: str | None = None
    least: str | None = None
    for name in inventory:
        quantity = inventory[name]
        if most is None or quantity > inventory[most]:
            most = name
        if least is None or quantity < inventory[least]:
            least = name

    if most is None or least is None:
        print("No items to compare.")
        return
    print(f"Item most abundant: {most} with quantity {inventory[most]}")
    print(f"Item least abundant: {least} with quantity {inventory[least]}")


def main() -> None:
    print("=== Inventory System Analysis ===")
    inventory = parse_inventory()
    print(f"Got inventory: {inventory}")
    print(f"Item list: {list(inventory.keys())}")
    total = sum(inventory.values())
    print(f"Total quantity of the {len(inventory)} items: {total}")
    print_percentages(inventory, total)
    print_most_and_least(inventory)

    new_item = "magic_item"
    suffix = 2
    while new_item in inventory:
        new_item = f"magic_item_{suffix}"
        suffix += 1
    inventory.update({new_item: 1})
    print(f"Updated inventory: {inventory}")


if __name__ == "__main__":
    main()
