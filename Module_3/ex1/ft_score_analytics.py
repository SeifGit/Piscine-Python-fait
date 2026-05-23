import sys


def main() -> None:
    new: list[int] = []
    for i in sys.argv[1:]:
        try:
            new.append(int(i))
        except ValueError:
            print(f"Invalid parameter: '{i}'")
    if not new:
        print("No scores provided. "
              "Usage: python3 ft_score_analytics.py <score1> <score2> ...")
        return
    print(f"Scores processed: {new}")
    print(f"Total players: {len(new)}")
    print(f"Total score: {sum(new)}")
    print(f"Average score: {sum(new) / len(new)}")
    print(f"High score: {max(new)}")
    print(f"Low score: {min(new)}")
    print(f"Score range: {max(new) - min(new)}")


if __name__ == "__main__":
    print("=== Player Score Analytics ===")
    main()
