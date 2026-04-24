import sys


class ArgErrors(Exception):
    def __init__(self, message: str):
        super().__init__(message)


def try_parse(value: str) -> int | None:
    try:
        return int(value)
    except ValueError:
        print(f"Invalid parameter: '{value}'")
        return None


def ft_score_analytics() -> None:
    print("=== Player Score Analytics ===")
    arr = sys.argv[1:]
    raised = "python3 ft_score_analytics.py <score1> <score2> ..."
    try:
        if not arr:
            raise ArgErrors(raised)
        new_list: list = []
        for x in arr:
            parsed = try_parse(x)
            if parsed is not None:
                new_list.append(parsed)
        if not new_list:
            raise ArgErrors(raised)
    except ArgErrors as e:
        print(f"No scores provided. Usage: {e}")
        return

    print(f"Scores processed: {new_list}")
    print(f"Total players: {len(new_list)}")
    print(f"Total score: {sum(new_list)}")
    print(f"Average score: {sum(new_list) / len(new_list)}")
    print(f"High score: {max(new_list)}")
    print(f"Low score: {min(new_list)}")
    print(f"Score range: {max(new_list) - min(new_list)}")


if __name__ == "__main__":
    ft_score_analytics()
