import sys

def main():
    print("=== Player Score Analytics ===")
    
    arguments = sys.argv[1:]
    scores = []

    for arg in arguments:
        try:
            val = int(arg)
            scores = scores + [val]
        except ValueError:
            print(f"Invalid parameter: '{arg}'")

    if len(scores) == 0:
        print("No scores provided. Usage: python3 ft_score_analytics.py <score1> <score2> ...")
        return

    total_pts = sum(scores)
    nb_players = len(scores)
    avg = total_pts / nb_players
    high = max(scores)
    low = min(scores)
    score_range = high - low

    print(f"Scores processed: {scores}")
    print(f"Total players: {nb_players}")
    print(f"Total score: {total_pts}")
    print(f"Average score: {avg}")
    print(f"High score: {high}")
    print(f"Low score: {low}")
    print(f"Score range: {score_range}")

if __name__ == "__main__":
    main()