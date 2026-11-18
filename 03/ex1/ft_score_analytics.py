import sys


def main():
    if len(sys.argv) < 2:
        print("=== Player Score Analytics ===")
        print("No scores provided. Usage: python3 ft_score_analytics.py <score1> <score2> ...")
        return
    len_arg = len(sys.argv)
    score = []

    for i in range(1, len_arg):
        try:
            score.append(int(sys.argv[i]))
        except ValueError:
            print(f"Invalid parameter: '{sys.argv[i]}'")
            return
    print(f"Scores processed:  {score}")
    print(f"Total players: {len_arg - 1}")
    print(f"Total score: {sum(score)}")
    print(f"Averge score: {sum(score) / len(score)}")
    print(f"Low score: {min(score)}")
    print(f"Score Range: {max(score) - min(score)}")


if __name__ == "__main__":
    main()
