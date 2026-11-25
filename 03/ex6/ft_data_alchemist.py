import random
from curses import keyname


def main() -> None:
    print("=== Game Data Alchemist ===")
    players = [
        "Alice",
        "bob",
        "Charlie",
        "dylan",
        "Emma",
        "Gregory",
        "john",
        "kevin",
        "Liam",
    ]
    print(f"Initial list of players: {players}")

    all_players_capitalized = [name.capitalize() for name in players]
    print(f"New list with all names capitalized: {all_players_capitalized}")

    player_only_capitalized = [name for name in players if name[0].isupper()]
    print(f"New list of capitalized names only: {player_only_capitalized}\n")

    score_dict = {
        name: random.randint(1, 10) for name in player_only_capitalized
    }
    print(f"Score dict: {score_dict}")

    score_average = round(sum(score_dict.values()) / len(score_dict), 2)
    print(f"Score average is {round(score_average, 2)}")

    players_sup_aver = {
        name: score_dict[name]
        for name in score_dict
        if score_dict[name] > score_average
    }
    print(f"High scores: {players_sup_aver}")


if __name__ == "__main__":
    main()
