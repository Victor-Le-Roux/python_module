import random


ACHIEVEMENTS = [
    "Crafting Genius",
    "Strategist",
    "World Savior",
    "Speed Runner",
    "Survivor",
    "Master Explorer",
    "Treasure Hunter",
    "Unstoppable",
    "First Steps",
    "Collector Supreme",
    "Untouchable",
    "Sharp Mind",
    "Boss Slayer",
    "Hidden Path Finder",
]


def gen_player_achievements() -> set[str]:
    count = random.randint(5, 9)
    return set(random.sample(ACHIEVEMENTS, count))


def main() -> None:
    print("=== Achievement Tracker System ===")
    alice = gen_player_achievements()
    bob = gen_player_achievements()
    charlie = gen_player_achievements()
    dylan = gen_player_achievements()
    players = (
        ("Alice", alice),
        ("Bob", bob),
        ("Charlie", charlie),
        ("Dylan", dylan),
    )
    for name, earned in players:
        print(f"Player {name}: {earned}")

    distinct = alice.union(bob, charlie, dylan)
    common = alice.intersection(bob, charlie, dylan)
    print(f"All distinct achievements: {distinct}")
    print(f"Common achievements: {common}")

    for name, earned in players:
        others: list[set[str]] = []
        for other_name, other_earned in players:
            if name != other_name:
                others.append(other_earned)
        print(f"Only {name} has: {earned.difference(*others)}")

    catalog = set(ACHIEVEMENTS)
    for name, earned in players:
        print(f"{name} is missing: {catalog.difference(earned)}")


if __name__ == "__main__":
    main()
