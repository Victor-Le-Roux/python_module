def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:
    if unit == "packets":
        description = f"{quantity} packets available"
    elif unit == "grams":
        description = f"{quantity} grams total"
    elif unit == "area":
        description = f"covers {quantity} square meters"
    else:
        print("Unknown unit type")
        return
    print(f"{seed_type.capitalize()} seeds: {description}")
