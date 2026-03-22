import sys

if __name__ == "__main__":
    lst = sys.argv
    args = []

    print("=== Player Score Analytics ===")
    if len(lst) == 1:
        print("No scores provided. Usage: python3 ft_score_analytics.py <score1> <score2> ...")
    else:
        try:
            for e in lst[1:]:
                args += [int(e)]
            print(f"Scores processed:", args)
            print(f"Total players: {len(args)}")
            print(f"Total score: {sum(args)}")
            print(f"Average score: {sum(args)/len(args)}")
            print(f"High score: {max(args)}")
            print(f"Low score: {min(args)}")
            print(f"Score range: {max(args) - min(args)}")
        except ValueError:
            print(f"oops, I typed {e} instead of a number")
