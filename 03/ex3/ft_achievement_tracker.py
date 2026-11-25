

class Player:
    def __init__(self, achievement):
        self.achievement = achievement


def print_achievement(Alice: Player, Bob: Player,Charlie: Player,Dylan: Player,distinct_achievement: set):
    print(f"Player Alice: {Alice.achievement}")
    print(f"Player Bob: {Bob.achievement}")
    print(f"Player Charlie: {Charlie.achievement}")
    print(f"Player Dylan: {Dylan.achievement}\n")

    print(f"All distinct achievements: {distinct_achievement}\n")


def unique_achievement(Alice: Player, Bob: Player, Charlie: Player, Dylan: Player,distinct_achievement: set):
    print(f"Only Alice has:{Alice.achievement.difference(Bob.achievement,Charlie.achievement,Dylan.achievement)}")
    print(f"Only Bob has:{Bob.achievement.difference(Alice.achievement,Charlie.achievement,Dylan.achievement)}")
    print(f"Only Charlie has:{Charlie.achievement.difference(Alice.achievement,Bob.achievement,Dylan.achievement)}")
    print(f"Only Dylan has:{Dylan.achievement.difference(Alice.achievement,Charlie.achievement,Bob.achievement)}\n")


def missing_achievement(Alice: Player, Bob: Player, Charlie: Player, Dylan: Player,distinct_achievement: set):
    print(f"Alice is missing: {set(distinct_achievement).difference(Alice.achievement)}")
    print(f"Bob is missing: {set(distinct_achievement).difference(Bob.achievement)}")
    print(f"Charlie is missing: {set(distinct_achievement).difference(Charlie.achievement)}")
    print(f"Dylan is missing: {set(distinct_achievement).difference(Dylan.achievement)}")


def main():
    distinct_achievement = {
            "Crafting Genius", "Strategist", "World Savior",
            "Speed Runner", "Survivor", "Master Explorer", "Treasure Hunter",
            "Unstoppable", "First Steps", "Collector Supreme", "Untouchable",
            "Sharp Mind", "Boss Slayer"}
    Alice = Player(achievement={
        "Crafting Genius", "World Savior", "Master Explorer",
        "Collector Supreme", "Untouchable", "Boss Slayer"})
    Bob = Player(achievement={
        "Crafting Genius", "Strategist",
        "World Savior", "Master Explorer",
        "Unstoppable", "Collector Supreme", "Untouchable"})
    Charlie = Player(achievement={
        "Strategist", "Speed Runner", "Survivor",
        "Master Explorer", "Treasure Hunter",
        "First Steps", "Collector Supreme",
        "Untouchable", "Sharp Mind"})
    Dylan = Player(achievement={
        "Strategist", "Speed Runner", "Unstoppable",
        "Untouchable", "Boss Slayer"})

    print("=== Achievement Tracker System ===\n")
    print_achievement(Alice, Bob, Charlie, Dylan, distinct_achievement)

    print(f"Common achievements: {set(Alice.achievement).intersection(Bob.achievement,Charlie.achievement, Dylan.achievement)}\n")

    unique_achievement(Alice, Bob, Charlie, Dylan, distinct_achievement)
    missing_achievement(Alice, Bob, Charlie, Dylan, distinct_achievement)


if __name__ == "__main__":
    main()
